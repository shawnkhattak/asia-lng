[[Glossary]] · [[Data rules]] · [[Japan sources]]

## Reading the proposed records

A release is one publisher edition. A fetch is one retrieval. A report can be retrieved many times. Evidence identifies the cell or passage behind a number. These tables describe the intended research data, not a deployed database. A question mark means the field can be null. All others are required for accepted records.

```mermaid
erDiagram
    RELEASE ||--|{ FETCH : retrieved
    RELEASE ||--o{ EVIDENCE : contains
    EVIDENCE ||--o{ TRADE : supports
    EVIDENCE ||--o{ STOCK : supports
    EVIDENCE ||--o{ WEATHER : supports
    EVIDENCE ||--o{ CLAIM : supports
    EVENT ||--|{ CLAIM : groups
```

The diagram shows primary evidence. Preserve additional references for individual fields, such as separate quantity and value columns.

## Shared evidence and dates

| Field | Type | Meaning |
| --- | --- | --- |
| release_id, evidence_id | text | Stable identifiers for edition and locator |
| source_url, locator | text | Original URL and page, row, column or passage |
| observed_on | date | Local observation day, first of month for monthly series, announcement day for news |
| released_on, released_at | date?, timestamp with zone? | Publication date and exact instant where available. Never invent midnight. |
| collected_at | timestamp with zone | Time the system retrieved the release |
| approved_at | timestamp with zone? | Required to appear in accepted views |
| raw_value, raw_unit | text?, text? | Literal source cells before normalization |
| flag, source_flag | text, text? | Internal quality status and unchanged local symbol |

## Trade · one partner per month and direction

| Field | Type | Unit or definition |
| --- | --- | --- |
| reporter, partner | text | Reporting territory and partner codes |
| flow, partner_basis | text | Import, export or re-export. Origin, consignment or destination. |
| commodity_code, codebook_year | text, integer | Preserve local product code and applicable edition |
| tonnes | decimal? | Metric tonnes, null when unknown or withheld |
| value_local, currency | decimal?, text? | Full currency units and three-letter currency code required together |
| value_multiplier, valuation_basis | decimal?, text? | Published scale and CIF, FOB or unknown |
| unit_value | decimal? | Local currency per tonne when mass is positive and value is available |

## Utility inventory · one reference day and group

| Field | Type | Unit or definition |
| --- | --- | --- |
| coverage_id, reporter | text | Versioned list of covered utilities and territory |
| tonnes, multiplier | decimal?, decimal? | Stored mass and source-to-tonnes factor |
| reference_kind | text | Weekend, month-end or other explicit snapshot |

## Announcements · one attributed claim per field

| Field | Type | Meaning |
| --- | --- | --- |
| event_id, document_id, language | text | Link multiple reports to one event |
| event_type, stage | text | Agreement, outage or tender and its reported status |
| buyer, seller, destination | text? | Identify separately. Buyer location cannot establish delivery location. |
| annual_volume, volume_unit | decimal?, text? | Contract rate and unit, such as MTPA, required together |
| effective_period, date_precision | text?, text? | Preserve a year-only start such as 2028 |
| evidence_id, review_status | text | Source span and decision for each claim |

## Weather · one station and local day

| Field | Type | Meaning |
| --- | --- | --- |
| station_id, station_scheme, timezone | text | Keep the identifier system and local time zone |
| mean_c, base_c | decimal?, decimal? | Mean temperature and declared degree-day base in °C |
| hdd, cdd | decimal? | °C-days, null if temperature or quality is inadequate |
| quality_code | text? | Native observation flag, including station changes |

## Synthetic trade record

This is an illustrative normalized record. The [offline fixture](https://github.com/shawnkhattak/asia-lng/blob/main/examples/trade.json) stores a smaller set of fields.

```json
{
  "release_id": "sample-2", "evidence_id": "example-qa",
  "source_url": "https://example.org/synthetic.csv", "locator": "row 2",
  "observed_on": "2025-12-01", "released_on": null, "released_at": null,
  "collected_at": "2026-02-20T08:00:00Z", "approved_at": "2026-02-20T09:00:00Z",
  "reporter": "JP", "partner": "QA", "flow": "import", "partner_basis": "origin",
  "commodity_code": "271111000", "codebook_year": 2025, "tonnes": 300,
  "raw_value": "24000", "raw_unit": "thousand JPY", "value_multiplier": 1000,
  "value_local": 24000000, "currency": "JPY", "valuation_basis": "CIF",
  "unit_value": 80000, "flag": "reported", "source_flag": null
}
```

[Database design](https://github.com/shawnkhattak/asia-lng/blob/main/docs/04-data-model.md)
