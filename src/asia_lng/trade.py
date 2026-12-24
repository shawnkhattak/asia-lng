"""Compatibility adapter for the original Japan teaching example."""
from .markets import totals, amount


def snapshot(editions, cutoff, month="2025-12"):
    scope = dict(market="JP", flow="import", partner_basis="origin", currency="JPY")
    normalized = [
        {**scope, "month": e["month"], "approved": e["approved"],
         "rows": [{"partner": r["origin"], "tonnes": r["tonnes"],
                   "value_local": amount(r["thousand_jpy"]) * 1000}
                  for r in e["rows"]]}
        for e in editions if e["month"] == month
    ]
    try:
        return totals(normalized, cutoff, month=month, **scope)
    except ValueError as exc:
        if str(exc) == "Duplicate partner":
            raise ValueError("Duplicate origin") from exc
        raise
