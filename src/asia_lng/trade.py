"""Select one complete version of a synthetic monthly trade release."""
from datetime import datetime
from decimal import Decimal


def snapshot(editions, cutoff, month="2025-12"):
    limit = datetime.fromisoformat(cutoff)
    eligible = [
        entry for entry in editions
        if entry["month"] == month and datetime.fromisoformat(entry["approved"]) <= limit
    ]
    if not eligible:
        return None
    chosen = max(eligible, key=lambda e: datetime.fromisoformat(e["approved"]))
    rows = chosen["rows"]
    if not rows:
        raise ValueError("Empty release")
    if len({row["origin"] for row in rows}) != len(rows):
        raise ValueError("Duplicate origin")
    tonnes = sum(Decimal(row["tonnes"]) for row in rows)
    yen = sum(Decimal(row["thousand_jpy"]) * 1000 for row in rows)
    return tonnes, yen, yen / tonnes if tonnes else None
