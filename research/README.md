# Asia LNG research design

The first study evaluates collection methods. The second studies LNG market behavior once the data support it. These are prospective protocols. The current [offline demonstration](https://github.com/shawnkhattak/asia-lng/wiki/Getting-started) uses invented observations.

## Study 1 · Can the collection process transfer between markets?

Start in Japan with a monthly customs export, utility stock PDF, corporate announcement and weather form. Establish a scripted baseline before introducing agent assistance. Measure correctness, review time, maintenance effort and cost under matched conditions. Repeat the trade task in a second eligible market selected by evidence using the [same interface](../docs/07-integration.md). Retain failed attempts in the results.

Read the [seven evaluation protocols](experiments.md). Use the [market intake template](market-template.json) to document a prospective dataset. Commit only metadata cleared for public use.

## Study 2 · What changes when source coverage changes?

The unit is one reporter, trade direction, partner basis, partner and calendar month. Begin with Japanese imports by origin. Study exporter destinations and re-exports separately. See the [regional inclusion rules](../docs/09-coverage.md). A national value is valid only after reconciliation. A regional value is valid only for named members on a documented common basis.

| Question | Design | What could mislead us? |
| --- | --- | --- |
| Has dependence on a small set of suppliers increased? | Divide each origin's mass by the monthly control. Sum squared shares on a 0–1 scale. Compare the same months and markets across years. | Suppression, changing definitions and hidden transit flows |
| Do colder months coincide with increased imports? | Calculate daily HDD as max(0, 18°C minus daily mean), then sum complete months. Test contemporaneous and one-month lag associations separately. | Procurement lead times, generation mix, inventories and station choice |
| Does a model improve on last year's monthly quantity? | Use expanding training windows and compare against the same month one year earlier. Score mean absolute error in tonnes over identical forecast origins. | Revised releases, weather data unavailable at forecast time and short histories |

**Concentration example.** One supplier gives 1. Two suppliers with equal shares give 0.5. Where 10% is suppressed, show a sensitivity range using explicitly stated assumptions about how that mass is distributed. Never present the incomplete sum as exact.

**Weather design.** Predefine stations, calendar, geographic scope and alternative temperature bases before inspection. Use month-of-year controls and document trends and serial dependence when there are enough observations. A single twelve-month export demonstrates collection, not a credible basis for estimating seasonal effects. Report descriptive tables when the design cannot support inference.

## Supply, hubs and demand

For exporters, compare monthly export tonnes by destination with documented capacity changes or outages. Do not infer production from shipments. For trading hubs, separate imports, domestic exports, re-exports, bunkering and transit. Match reported exports to counterpart imports only as a diagnostic, allowing for shipping time. Report discrepancies before inferring diversions.

For demand, study power generation, stock changes, weather and industrial activity alongside imports. Verify utility coverage before interpreting inventory changes. Code contracts, tenders, disruptions and policy announcements as dated events. Keep capacities, commitments and delivered flows separate. Test sensitivity to changing members and reporting delays.

## Replication checklist

- Freeze a dated eligibility matrix and record release IDs, code revision, retrieval and approval cutoffs, exclusions, units and allowed uses.
- Produce a table of rows retained and lost at each filter. Report changes in the member set next to any regional series.
- For historical forecasts distinguish publication time from system approval time. Exclude unknowable release histories from real-time claims. Report revised-data exercises separately.
- Keep inputs private when required. Publish permitted source references, transformations, synthetic fixtures and instructions for rebuilding the tables.
- Have a second run reproduce the accepted row counts, totals and derived metrics. Record discrepancies and unresolved limitations before release.

[Regional milestones](../docs/08-roadmap.md) · [Database design](../docs/04-data-model.md)
