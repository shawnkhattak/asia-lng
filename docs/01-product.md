# 1 · Product and release plan

## Regional objective

Study how LNG moves into, out of and within Asia, who supplies each market, and how trade relates to storage, weather, infrastructure and procurement. Japan is the first end-to-end pilot. The framework must work when a reporter exports, re-exports or does all three. No specific second market is mandatory.

The product is a set of traceable observations, coverage decisions and reproducible analyses. Each comparison names its members and periods. See the [regional research design](../research/README.md) and [coverage policy](09-coverage.md).

## Japan pilot

The first user is an analyst who currently visits multiple Japanese sites, downloads releases, translates headings and builds a spreadsheet by hand. Give that analyst a reproducible answer and an audit trail. A second user, the operator, needs to see which releases are late, changed or awaiting review.

## Decisions for the first release

- Use one Python repository and one PostgreSQL database. Keep original files outside Git. Give each dataset a separately testable adapter.
- Treat trade volumes and values as two measures of the same customs record. This saves a second collection job and keeps numerator and denominator in the same vintage.
- Include two parallel paths for structured statistics and reported events. Connect them through dates, organizations and geography. Never infer that a headline caused a volume change.
- Default to free public sources and zero paid model calls. Support manual downloads, deterministic extraction and a manual review queue even when no model is configured.
- Defer vessel tracking, proprietary price assessments, predictive models, global coverage, vector search and a standalone API. Introduce them only for a demonstrated use case with a viable data source.

## Release sequence

Planning ranges assume one developer, regular focused work and accessible source files. Use exit criteria to control scope. Estimates exclude waiting for approvals, missing archives and provider changes.

| Milestone | Effort | Demonstration required |
| --- | --- | --- |
| A · Source evidence | 2–3 days | A reviewer can reproduce the source selection, confirm scale and locate the national comparison total. |
| B · First month | 4–6 days | One verified month produces an origin table with links, a reconciled national total and an idempotent rerun. |
| C · Trade history | 4–6 days | Twelve consecutive months, a revision replay, a gap report and a CSV export. Tag v0.1.0. |
| D · Stocks and news | 5–8 days | A Japanese inventory PDF and a bilingual announcement yield separate, reviewable records. A repeated story adds evidence once. |
| E · Browser and discovery | 4–7 days | An interactive public source can be replayed without an LLM. A simulated layout change creates a repair proposal. |
| F · Japan pilot | 4–6 days plus observation | An analyst can use all four source families and an operator can recover a failed refresh. Tag v0.2.0 after the observation window. |

## Analyst views

1. **Trade explorer.** Month selector, vintage cutoff, reconciled total and origin share table with month-on-month and year-on-year changes. Hide comparisons for missing periods or zero denominators. Show coverage and provisional status beside every result.
2. **Inventory and weather.** Show weekend stocks for covered utilities with station-level temperatures on a separate panel. Do not fill gaps or draw a national demand conclusion from one city.
3. **Events.** Filter by buyer, seller, event type, announcement date, effective date and review status. Open source evidence from each field. Separate signed agreements, proposed agreements, amendments and actual deliveries.
4. **Operations.** Last checked, newest period, last successful publication, expected release, failed attempts, review backlog and next action. A healthy check with unchanged data is distinct from a new publication.

## Pilot scorecard

| Measure | Release target | How to evaluate |
| --- | --- | --- |
| Traceability | All published observations and event claims | Follow every foreign key to source version and locator. |
| Trade coverage | 12 consecutive months | Compare a calendar spine to approved releases and national totals. |
| Safe replay | Zero extra accepted facts | Repeat the same inputs, including a simulated interrupted write. |
| Stocks | Two distinct reference dates | Compare labels, dates, scale and coverage against the PDFs manually. |
| Event quality | At least 95% precision on populated required fields and 90% recall of supported required fields | Freeze 20 manually labeled items before tuning. Include non-contracts, translations and amendments. Report counts as well as rates. Keep human review mandatory. |
| Reliability | 14 consecutive days of scheduled checks | Account for every planned run, including failures and unchanged sources. Recover one deliberate failure. |
| Cost | No paid inference on normal trade refresh | Record model calls, bytes, duration and retries per run. |

## Expansion rule

Target January 2015 onward for trade after the twelve-month test. Publish a coverage matrix by dataset, year and vintage availability. Do not promise the same start date for other series. Select the next market by scoring primary-source availability, historical depth, reproducibility, usable terms and incremental analyst value from 0–2 each. Any unresolved access restriction blocks activation regardless of score.

Score each market and measure separately. A West Asian supply series, South Asian import table or Southeast Asian re-export series can expose assumptions that a second importer would miss. Select a compatible second series for transfer testing and a deliberately different series to test exclusion rules. Keep the results distinct.
