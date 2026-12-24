# Adding a market

Japan establishes the baseline. Any eligible market can test transfer. Start with imports by origin, then test exports by destination and re-exports separately. See [coverage policy](09-coverage.md). Each additional measure, such as a utility stock level, needs a separate coverage decision.

## Interface boundary

```mermaid
flowchart TD
  A["Japan adapter"] --> C["Typed observation"]
  B["Second market adapter"] --> C
  C --> D{"Scope and units verified?"}
  D -->|No| E["Hold with evidence"]
  D -->|Yes| F["Compare with same-edition control"]
  F -->|Mismatch| E
  F -->|Match| G["Publish complete market-month"]
```

| Local to each source | Shared across markets |
| --- | --- |
| Navigation, file encoding and native headers | Retrieval receipts, content hashes and retries |
| Local commodity suffixes and effective dates | Versioned product mapping and scope checks |
| Currency, reporting scale and quantity columns | Decimal arithmetic and conversion records |
| Partner codebook and meaning | Dated mappings and duplicate detection |
| Release calendars, correction notices and flags | Atomic publication, prior cutoffs and coverage reports |

## First implementation

1. Save a Japanese reference export and its source IDs, control totals, row counts and sorted digest at two cutoffs. Run the offline example separately. Synthetic equality alone cannot validate real trade data.
2. Copy [the planning template](../research/market-template.json) outside the active catalog. Use one entry per source and metric. Record unknowns as null. Keep automatic retrieval disabled until review. The template is a design document, not runtime configuration.
3. Put source-specific code under the proposed countries directory. Implement discover, acquire, parse and normalize as in the [architecture](02-architecture.md). Parsers must accept stored inputs without network access. Pass references to evidence and literal values with the normalized rows.
4. Validate the reporting month, flow, commodity mapping, partner role, unit, valuation basis and release edition. Deduplicate on dataset, edition, period, reporting territory, flow, commodity, partner basis and partner. Retain originals even when a mapping fails.
5. Compare with an independent official total for the same scope and edition. Record differences for both mass and value. Default tolerance is zero. Document any allowance for official rounding and hold unexplained mismatches.
6. Run the tests below on both adapters. Keep earlier approved versions queryable and publish an entire accepted month in a single transaction. If release order cannot be established, require review.

## Tests before opening a second market

| Fixture | Expected behavior |
| --- | --- |
| Same import given twice | One accepted month and two retrieval records |
| Header still says quantity but unit changes | Reject until the mapping is reviewed |
| Annual total plus monthly columns | Only the requested month enters the control |
| Withheld partner quantity | Preserve suppression, flag incomplete coverage |
| Partner removed in an approved correction | New cutoff removes that row, old cutoff retains it |
| Identical partner and month in two markets | Distinct observations with their own evidence |
| Origin in one file and consignment in another | Keep separate series and block pooled origin shares |
| Pending rights or unrecognized destination host | No scheduled request |

## Comparison decision

Record a decision for each pair of measures, with reviewer, date, source versions and reason. **Comparable** requires compatible definitions. **Transformed** requires a repeatable conversion and a before-and-after example. **Excluded** preserves the native series and gives a reason. Missing observations must never become zeros through joins.

Example: a yen-denominated CIF import value and a local-currency value with unknown valuation basis cannot support a price comparison. Verified tonnes may still qualify for a volume comparison. Never assume a constant conversion from gas volume or energy to LNG mass.
