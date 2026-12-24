[[Glossary]] · [[Data dictionary]] · [[Agent evaluation]]

## Can we compare Asian LNG markets on the same basis?

Start with a market, product, flow, partner definition, period and source version. Compare supplier concentration for importers and destination concentration for exporters separately. Count one reporting side of a trade. Arrival in one month may reflect departure in another. Mirror records are checks, not extra cargoes.

For each eligible market-month, divide tonnes from each partner by the reconciled total. Sum squared shares. Equal halves yield 0.5, a single supplier gives 1. Show uncertainty from withheld shares. Freeze members and reporting periods before comparing across years.

## Demand study · do colder months precede higher imports?

For station-day mean temperature **T** in °C and a declared base **B = 18°C**, use

- **HDD** = max(0, B − T) in °C-days.
- **CDD** = max(0, T − B) in °C-days.

At 12°C this gives six heating degree days and zero cooling degree days. Sum valid daily observations over a complete local month. Declare the base, station selection and weights before estimation. Test 15°C and 20°C as sensitivity checks. A single city cannot represent a country without evidence.

| Variable | Role and unit | Timing to test |
| --- | --- | --- |
| LNG imports | Outcome, tonnes per market-month | Month t |
| HDD and CDD | Exposure, °C-days | t and t−1 separately |
| Utility inventory | Prior stock, tonnes for a stable utility group | Last available reference before t, record its age |
| Nuclear generation | Candidate control, GWh if available | t for description, lagged for forecasting |
| Seasonality and market | Month-of-year and market controls | Same sample throughout |
| Contract or outage announcement | Reviewed event date and stage | Event month and following month |

Predefine lags and report missing controls. Estimate specifications with and without prior inventories because storage decisions may respond to expected weather. Do not add signed annual commitments to actual monthly imports. Distinguish announcement date from effective date and count a bilingual announcement once.

A year of data can test collection. It cannot establish robust seasonal effects. Use longer histories, record the number of independent markets and periods, and account for serial dependence. Report associations without claiming causality. For forecasts, exclude information unavailable at the prediction cutoff and compare with the same month last year.

[Research design](https://github.com/shawnkhattak/asia-lng/blob/main/research/README.md) · [Experiment protocols](https://github.com/shawnkhattak/asia-lng/blob/main/research/experiments.md)
