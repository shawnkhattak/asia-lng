import argparse
import csv
import re
from dataclasses import asdict, fields
from datetime import UTC, datetime
from pathlib import Path
from subprocess import CalledProcessError
from tempfile import TemporaryDirectory

from .adapters import jp_customs
from .reconcile import reconcile
from .schema import Trade

ADAPTERS = {"jp": jp_customs.batches}


def run(market, months, cutoff, output):
    count = 0
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp:
        staged = Path(tmp) / "trade.csv"
        with staged.open("w", encoding="utf8", newline="") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=[f.name for f in fields(Trade)]
                + ["sequence", "detail_sha256", "control_sha256"],
                lineterminator="\n",
            )
            writer.writeheader()
            seen = []
            for rows, control, edition in ADAPTERS[market](
                months, cutoff, Path("data/raw")
            ):
                reconcile(rows, control)
                seen.append(control.month)
                for row in sorted(rows, key=lambda r: r.partner):
                    writer.writerow(
                        {
                            **asdict(row),
                            "published_at": row.published_at.isoformat(),
                            "sequence": edition.get("sequence"),
                            "detail_sha256": edition["detail"]["sha256"],
                            "control_sha256": edition["control"]["sha256"],
                        }
                    )
                    count += 1
                print(
                    f"{control.month} OK  {control.tonnes:,} tonnes  {control.value_local:,} {control.currency}"
                )
            if seen != months:
                raise ValueError("incomplete or unexpected months")
        staged.replace(output)
    print(f"{count} rows written to {output}")


def main():
    parser = argparse.ArgumentParser(prog="asia-lng")
    parser.add_argument("command", choices=["run"])
    parser.add_argument("market", choices=ADAPTERS)
    period = parser.add_mutually_exclusive_group(required=True)
    period.add_argument("--month", metavar="YYYY-MM")
    period.add_argument("--year", metavar="YYYY")
    parser.add_argument(
        "--cutoff", type=datetime.fromisoformat, default=datetime.now(UTC)
    )
    args = parser.parse_args()
    window = args.month or args.year
    if not re.fullmatch(
        r"[0-9]{4}-(0[1-9]|1[0-2])" if args.month else r"[0-9]{4}", window
    ):
        parser.error("expected YYYY-MM or YYYY")
    months = (
        [args.month] if args.month else [f"{args.year}-{i:02}" for i in range(1, 13)]
    )
    try:
        run(
            args.market,
            months,
            args.cutoff,
            Path("data") / f"{args.market}_{window}.csv",
        )
    except (ValueError, KeyError, OSError, CalledProcessError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
