from dataclasses import asdict, replace
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from asia_lng.__main__ import main
from asia_lng.adapters import jp_customs as jp
from asia_lng.reconcile import reconcile
from asia_lng.schema import Trade, edition_for

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests/fixtures"
ED = jp.catalog()["editions"][0]
STAMP = datetime.fromisoformat(ED["published_at"])
MONTHS = [f"2025-{n:02}" for n in range(1, 13)]


def fixture_pair():
    return {k: FIX / f"{k}.csv" for k in ("detail", "control")}


@pytest.fixture
def december():
    return [
        jp.parse(path, key, MONTHS, STAMP)["2025-12"]
        for key, path in fixture_pair().items()
    ]


def test_annual_export(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(jp, "fetch", lambda *_: fixture_pair())
    monkeypatch.setattr(
        "sys.argv",
        ["asia-lng", "run", "jp", "--year", "2025", "--cutoff", STAMP.isoformat()],
    )
    main()
    assert (
        Path("data/jp_2025.csv").read_bytes()
        == (ROOT / "exports/jp_2025.csv").read_bytes()
    )


def test_december(december):
    rows, [control] = december
    reconcile(rows, control)
    assert len(rows) == 17
    assert (control.tonnes, control.value_local) == (6538367, 561150364000)
    for bad in (
        rows[:-1],
        rows + rows[:1],
        [],
        [replace(rows[0], flag="estimated"), *rows[1:]],
    ):
        with pytest.raises(ValueError):
            reconcile(bad, control)
    for field in ("tonnes", "value_local"):
        with pytest.raises(ValueError, match=field):
            reconcile(rows, replace(control, **{field: getattr(control, field) + 1}))


def test_contract(december):
    row = december[0][0]
    data = asdict(row)
    del data["flag"]
    with pytest.raises(TypeError):
        Trade(**data)
    for field, bad in [
        ("flag", ""),
        ("flag", "unknown"),
        ("published_at", STAMP.replace(tzinfo=None)),
    ]:
        with pytest.raises(ValueError):
            replace(row, **{field: bad})
    for value in (Decimal(-1), Decimal("NaN"), Decimal("Infinity"), 1.0, None):
        for field in ("value_local", "tonnes"):
            with pytest.raises(ValueError):
                replace(row, **{field: value})


def test_revisions():
    early = STAMP - timedelta(seconds=1)
    old = {**ED, "published_at": early.isoformat()}
    assert edition_for([ED, old], 2025, early) == old
    with pytest.raises(ValueError):
        edition_for([ED], 2025, early)
    with pytest.raises(ValueError):
        edition_for([ED], 2025, STAMP.replace(tzinfo=None))
    with pytest.raises(ValueError):
        edition_for([ED, ED], 2025, STAMP)
    assert (
        edition_for([{**ED, "sequence": i} for i in (2, 1)], 2025, STAMP)["sequence"]
        == 2
    )


def test_access(tmp_path, monkeypatch):
    monkeypatch.setattr(
        jp.subprocess, "run", lambda *_a, **_kw: pytest.fail("unexpected network")
    )
    for changes in ({"enabled": False}, {"access_review": "pending"}, {"hosts": []}):
        with pytest.raises(ValueError):
            jp.fetch({**jp.catalog(), **changes}, ED, tmp_path)
    for base in (
        "http://www.e-stat.go.jp",
        "https://www.e-stat.go.jp.example",
        "https://evil@www.e-stat.go.jp",
    ):
        item = {
            **ED["control"],
            "url": ED["control"]["url"].replace("https://www.e-stat.go.jp", base),
        }
        with pytest.raises(ValueError):
            jp.fetch(jp.catalog(), {**ED, "control": item}, tmp_path)


def test_archive(tmp_path, monkeypatch):
    pair = fixture_pair()
    ed = dict(ED)
    for role, path in pair.items():
        ed[role] = {**ED[role], "sha256": jp.sha256(path.read_bytes()).hexdigest()}

    def download(args, check):
        target = Path(args[-2])
        target.write_bytes(pair[target.stem].read_bytes())

    monkeypatch.setattr(jp.subprocess, "run", download)
    with pytest.raises(ValueError, match="changed"):
        jp.fetch(jp.catalog(), ED, tmp_path)
    paths = jp.fetch(jp.catalog(), ed, tmp_path)
    assert paths["detail"].read_bytes() == pair["detail"].read_bytes()
    paths["detail"].write_bytes(b"damaged")
    with pytest.raises(ValueError, match="damaged"):
        jp.fetch(jp.catalog(), ed, tmp_path)


def test_reject_bad_input(tmp_path):
    for field in ("", "-", "1.2", "NaN"):
        with pytest.raises(ValueError):
            jp.number(field)
    path = tmp_path / "wrong.csv"
    path.write_text(fixture_pair()["control"].read_text().replace(",MT,", ",KG,"))
    with pytest.raises(ValueError, match="tonnes"):
        jp.parse(path, "control", MONTHS, STAMP)


def test_failed_run_preserves_previous_table(tmp_path, monkeypatch):
    output = tmp_path / "data/jp_2025-12.csv"
    output.parent.mkdir()
    output.write_text("previous")
    bad = tmp_path / "bad.csv"
    bad.write_text(fixture_pair()["control"].read_text().replace("6538367", "6538368"))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(jp, "fetch", lambda *_: {**fixture_pair(), "control": bad})
    monkeypatch.setattr(
        "sys.argv",
        ["asia-lng", "run", "jp", "--month", "2025-12", "--cutoff", STAMP.isoformat()],
    )
    with pytest.raises(SystemExit):
        main()
    assert output.read_text() == "previous"
