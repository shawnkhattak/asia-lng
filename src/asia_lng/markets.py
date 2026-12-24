"""Shared offline market catalog and single-series trade calculations."""
import json
from datetime import datetime
from decimal import Decimal


def sources(directory, market=None):
    seen = set()
    for path in sorted(directory.glob("*.json")):
        for item in json.loads(path.read_text(encoding="utf-8")):
            key = item["id"]
            if not item["market"] or key in seen:
                raise ValueError(f"Missing market or duplicate source: {key}")
            seen.add(key)
            if market is None or item["market"] == market:
                yield item


def instant(value):
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("Time zone required")
    return stamp


def amount(value):
    n = Decimal(str(value))
    if not n.is_finite() or n < 0:
        raise ValueError("Invalid quantity or amount")
    return n


def totals(releases, cutoff, *, market, month, flow, partner_basis, currency):
    """One complete LNG edition per query. Values are in local currency units."""
    if flow not in {"import", "export", "re-export"}:
        raise ValueError("Unknown flow")
    scope = dict(market=market, month=month, flow=flow,
                 partner_basis=partner_basis, currency=currency)
    if not all(scope.values()):
        raise ValueError("Incomplete scope")
    limit = instant(cutoff)
    eligible = {}
    for edition in releases:
        if any(edition[k] != v for k, v in scope.items()):
            continue
        at = instant(edition["approved"])
        if at <= limit:
            if at in eligible and eligible[at] != edition:
                raise ValueError("Conflicting versions at one approval time")
            eligible[at] = edition
    if not eligible:
        return None
    rows = eligible[max(eligible)]["rows"]
    if not rows:
        raise ValueError("Empty release")
    if len({r["partner"] for r in rows}) != len(rows):
        raise ValueError("Duplicate partner")
    if any(not r["partner"] or r.get("flag", "reported") != "reported" for r in rows):
        raise ValueError("Incomplete partner detail")
    tonnes = sum(amount(r["tonnes"]) for r in rows)
    value = sum(amount(r["value_local"]) for r in rows)
    return tonnes, value, value / tonnes if tonnes else None
