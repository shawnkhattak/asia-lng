[[Getting started]] · [[Data dictionary]] · [[Glossary]]

## One month, two answers

Both tables use the synthetic December 2025 imports. The cutoff asks which complete version the system had approved by midnight UTC on the selected date.

### February 1 cutoff · original

| Origin | Tonnes | JPY | JPY/t |
| --- | ---: | ---: | ---: |
| Australia | 100 | 6,000,000 | 60,000 |
| Qatar | 300 | 24,000,000 | 80,000 |
| **Total** | **400** | **30,000,000** | **75,000** |

Divide 30 million by 400. Averaging the two supplier rates equally would give 70,000 and underweight the larger delivery.

### March 1 cutoff · correction approved February 20

| Origin | Tonnes | JPY | JPY/t |
| --- | ---: | ---: | ---: |
| Qatar | 300 | 24,000,000 | 80,000 |
| **Total** | **300** | **24,000,000** | **80,000** |

The correction replaces the entire month. Picking the latest row per supplier would accidentally retain Australia. The price per tonne rose solely because the cheaper row was removed.

## Proposed publication rules

- **Rounding.** Keep the literal cell, scale and decimal precision. Multiply thousands of yen once by 1,000. Sum before dividing. Round for display only. Require exact reconciliation unless the publisher’s rounding convention justifies a documented tolerance.
- **Currency.** Keep native values and valuation basis. Never sum unlike currencies. A separate FX series must cite the rate source, date, direction and averaging rule. If the quote is local units per USD, divide local value by that rate. Without a valid rate, leave converted value null.
- **Zero.** Record zero only when an explicit cell or publisher rule supports it. Save the locator. A rounded zero need not mean no trade. Zero mass yields no unit value. Missing partners do not imply zero.
- **Revisions.** Save the observation period and publication, collection and approval dates separately. A downloaded final file cannot recreate past preliminary estimates.
- **News.** Link translations to the same event when verified. Preserve conflicting claims. An agreement for future deliveries does not count as observed imports.

| Proposed flag | Treatment |
| --- | --- |
| reported | Use if all other checks pass |
| provisional | Keep the edition visible and distinguish it from final data |
| withheld | Preserve the original symbol and withhold incomplete totals |
| missing | Leave null and document the gap |
| invalid | Hold for review |
| estimated | Keep separate from measured observations |

These labels are internal. Map every publisher’s actual symbols explicitly. The offline calculator accepts reported rows only and assumes the fixture has already been reviewed.

[Customs methodology](https://www.customs.go.jp/toukei/sankou/howto/gaiyou_e.htm) · [Database design](https://github.com/shawnkhattak/asia-lng/blob/main/docs/04-data-model.md)
