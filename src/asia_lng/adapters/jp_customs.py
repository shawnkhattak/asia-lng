"""Japan Customs fixed annual CSV pair, read by month."""

import csv
import json
import re
import subprocess
from datetime import UTC, datetime
from decimal import Decimal
from hashlib import sha256
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from ..schema import Trade, edition_for

MONTHS = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]


def catalog():
    return json.loads(
        files("asia_lng.catalog").joinpath("japan.json").read_text(encoding="utf8")
    )


def validate(source, edition):
    if source["enabled"] is not True or source["access_review"] != "approved":
        raise ValueError("source disabled or unapproved")
    for role in ("detail", "control"):
        item = edition[role]
        url = urlsplit(item["url"])
        if (
            url.scheme != "https"
            or url.netloc != "www.e-stat.go.jp"
            or url.hostname not in source["hosts"]
            or url.path != "/en/stat-search/file-download"
            or not re.fullmatch(r"statInfId=[0-9]+&fileKind=1", url.query)
            or url.fragment
        ):
            raise ValueError("unapproved source URL")
        if not re.fullmatch("[0-9a-f]{64}", item["sha256"]):
            raise ValueError("invalid checksum")


def fetch(source, edition, raw: Path):
    validate(source, edition)
    paths = {}
    for role in ("detail", "control"):
        item = edition[role]
        folder = raw / item["sha256"]
        path = folder / (role + ".csv")
        if not folder.exists():
            raw.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=raw) as tmp:
                staged = Path(tmp) / path.name
                # Ignore curl configuration and never follow redirects.
                subprocess.run(
                    [
                        "curl",
                        "-q",
                        "--fail",
                        "--silent",
                        "--show-error",
                        "--proto",
                        "=https",
                        "--max-time",
                        "90",
                        "--output",
                        str(staged),
                        item["url"],
                    ],
                    check=True,
                )
                if sha256(staged.read_bytes()).hexdigest() != item["sha256"]:
                    raise ValueError(
                        f"{role} changed, review the release before importing"
                    )
                receipt = {
                    **item,
                    "collected_at": datetime.now(UTC).isoformat(),
                }
                (Path(tmp) / "receipt.json").write_text(
                    json.dumps(receipt, indent=2) + "\n"
                )
                Path(tmp).rename(folder)
        receipt = json.loads((folder / "receipt.json").read_text())
        if (
            any(receipt[k] != item[k] for k in ("url", "sha256"))
            or sha256(path.read_bytes()).hexdigest() != item["sha256"]
        ):
            raise ValueError(f"damaged {role} archive")
        paths[role] = path
    return paths


def number(text):
    if not text or not re.fullmatch("[0-9]+", text):
        raise ValueError(f"unrecognized customs field {text!r}")
    return Decimal(text)


def parse(path: Path, role: str, months: list[str], published_at: datetime):
    result = {m: [] for m in months}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        if ("Country" in headers) != (role == "detail") or len(headers) != len(
            set(headers)
        ):
            raise ValueError("unexpected customs header")
        for row in reader:
            if row["HS"] != "'271111000'":
                continue
            if row["Exp or Imp"] != "2" or row["Unit2"] != "MT" or None in row:
                raise ValueError("expected LNG imports in metric tonnes")
            partner = row.get("Country", "TOTAL")
            if role == "detail" and not re.fullmatch("[0-9]{3}", partner):
                raise ValueError("invalid origin code")
            for month in months:
                if row["Year"] != month[:4]:
                    raise ValueError("wrong edition year")
                tag = MONTHS[int(month[-2:]) - 1]
                result[month].append(
                    Trade(
                        "JP",
                        month,
                        "import",
                        partner,
                        number(row["Quantity2-" + tag]),
                        number(row["Value-" + tag]) * 1000,
                        "JPY",
                        "jp_customs_import",
                        published_at,
                        flag="reported",
                    )
                )
    return result


def batches(months: list[str], cutoff: datetime, raw: Path):
    source = catalog()
    edition = edition_for(source["editions"], int(months[0][:4]), cutoff)
    paths = fetch(source, edition, raw)
    stamp = datetime.fromisoformat(edition["published_at"])
    detail = parse(paths["detail"], "detail", months, stamp)
    controls = parse(paths["control"], "control", months, stamp)
    for month in months:
        if len(controls[month]) != 1:
            raise ValueError(f"{month} requires one national row")
        yield detail[month], controls[month][0], edition
