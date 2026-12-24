"""Read the pilot catalog or replay a synthetic trade correction."""
import argparse
import json
from datetime import date
from pathlib import Path

from .trade import snapshot
from .markets import sources

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    catalog = commands.add_parser("sources", help="List registered sources")
    catalog.add_argument("--market", type=str.upper, help="Reporting market code, e.g. JP")
    demo = commands.add_parser("demo", help="Replay the synthetic December 2025 example")
    demo.add_argument("--as-of", type=date.fromisoformat, default=date(2026, 3, 1),
                      help="Cutoff date at 00:00 UTC, YYYY-MM-DD")
    args = parser.parse_args()
    if args.command == "sources":
        items = list(sources(ROOT / "catalog", args.market))
        if not items:
            print("No sources registered for this market.")
        for item in items:
            print(f"{item['id']:20} {item['status']:12} {item['cadence']:10} {item['publisher']}")
        return
    editions = json.loads((ROOT / "examples/trade.json").read_text(encoding="utf-8"))
    cutoff = f"{args.as_of}T00:00:00Z"
    result = snapshot(editions, cutoff)
    print(f"Synthetic data | December 2025 | as of {cutoff}")
    if result is None:
        print("No approved version at this cutoff.")
        return
    tonnes, yen, average = result
    ratio = f"{average:,.2f} JPY/t" if average is not None else "no unit value"
    print(f"{tonnes:,} tonnes | {yen:,} JPY | {ratio}")


if __name__ == "__main__":
    main()
