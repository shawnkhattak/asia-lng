# Monthly trade contract

Each adapter exposes `batches(months, cutoff, raw)` for an ordered list of months within one year, an offset-aware instant and a local archive directory. Yield one `(origin_rows, national_row, edition)` per month in order. Both kinds of rows use [Trade](../src/asia_lng/schema.py). Only origin rows enter the export.

| Column | Meaning |
| --- | --- |
| market, flow | Two-letter reporting market and trade direction, currently JP and import |
| month | Calendar month of trade, YYYY-MM |
| partner | Origin code as text in the reporting authority’s classification. Keep leading zeros. TOTAL is reserved for the check. |
| tonnes | Metric tonnes, non-negative finite Decimal |
| value_local, currency | Declared value in whole currency units, non-negative finite Decimal and three-letter currency code |
| source_id | Catalog identifier, currently jp_customs_import |
| published_at | ISO 8601 timestamp with UTC offset for availability of the paired edition |
| flag | Required. reported, estimated or suppressed. Only suppressed measures may be null. |
| sequence | Optional non-negative integer for revisions with identical timestamps |
| detail_sha256, control_sha256 | Checksums of the two original files, also their local archive directory names |

## Which edition was available?

The cutoff defaults to the current instant. For example, append `--cutoff 2026-11-13T00:00:00+09:00` to the Japan command. Select the latest complete catalog edition at or before that instant. A tie needs distinct sequences on all tied editions. The highest wins. Never combine partners from different editions. An earlier cutoff than the first known edition fails, even when the trade month is older.

## What passes?

[Reconciliation](../src/asia_lng/reconcile.py) requires one national row and unique origins with the same market, month, direction, currency, source and release. Only reported observations qualify. Both sums must match exactly in local units. No rounding, foreign exchange conversion or filling missing cells with zero. The output replaces the previous file for that window only after every requested month passes.

A match checks arithmetic. It cannot establish that two markets define origin or valuation the same way. Document those definitions and map local partner codes before comparing markets.

## Development

Install with `python -m pip install ".[dev]"`. Run `pytest -q`, `ruff check`, `ruff format --check` and `python scripts/check.py`. Tests replay real source excerpts offline and compare the entire generated year with the checked-in CSV.
