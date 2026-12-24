# 6 · GitHub delivery backlog

Track progress in [GitHub milestones](https://github.com/shawnkhattak/asia-lng/milestones). Each row has a stable ID. Use labels area/source, area/data, area/agents, area/ops and area/product. Mark access or evidence blockers explicitly. A dependency means its acceptance tests must pass first. Keep each change reviewable and prefer one issue per pull request.

## A · Source evidence

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| A01 | Bootstrap Python project and checks | None | Fresh clone installs from lock file. Ruff, pytest and the planning check run offline. No secrets required. |
| A02 | Inspect 2025 fixed customs release | None | Record usage review, file selection, actual headers, unit scale, two manually checked origin rows and independent December control. If access is unresolved, record the blocker and use synthetic cases only. |
| A03 | Define typed registry and activation rules | A01, A02 | Load four candidates, reject unknown hosts and prevent pending sources from scheduling. Document approved manual import separately. |

## B · First month

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| B01 | Add PostgreSQL migrations and storage | A01 | New database migrates cleanly. One blob can back two fetches. Replaying a digest cannot create duplicate releases. |
| B02 | Implement private local file ingestion | A03, B01 | Import an allowed file with edition metadata, capture digest and reject an HTML error page. Tests need no network. |
| B03 | Extract monthly LNG rows | A02, B02 | Parse December only, retain locators and codes, exclude LPG, gaseous gas, totals and annual columns. |
| B04 | Normalize and reconcile | B03 | Pass both hand checks and the independent control. Wrong unit or missing origin triggers a held slice. |
| B05 | Publish and export one month | B04 | Rerun twice. Same accepted count, identical ordered CSV, evidence references and correct weighted value. A failed commit keeps the previous result. |

## C · Trade history · v0.1.0

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| C01 | Automate release discovery and acquisition | B05 | Resolve approved section by label, cache one download per edition and stop on unexpected layout or host. |
| C02 | Add revisions and as-of selection | B05 | Repeat the synthetic removal case in PostgreSQL. Out-of-order editions and duplicate approvals cannot overwrite current data. |
| C03 | Backfill twelve months | C01, C02 | Reconcile each period, expose gaps and resume interruption without duplicating prior months. No unverified month marked complete. |
| C04 | Deliver trade CLI and release note | C03 | Fresh setup reproduces twelve-month export, as-of output and coverage report. Document release dates, missing vintages and unit basis. |

## D · Stocks and news

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| D01 | Add review queue and evidence viewer | C02 | Show source locator, proposed value, flags, prior version and reviewer action. Changed input invalidates approval. |
| D02 | Parse Japanese inventory reports | D01 | Review two verified reference dates, scale and coverage. Ambiguous labels are held. One URL retains multiple permitted versions. |
| D03 | Collect JERA releases | A03, B02 | Capture permitted metadata, language variants, revisions and canonical URL. Ignore unrelated press items without losing audit counts. |
| D04 | Extract and reconcile contract claims | D01, D03 | Compare manual and optional model outputs on the frozen evaluation set. Duplicate languages yield one event. Unstated dates remain unknown. |
| D05 | Test a second news publisher | D04 | Review terms and add one permitted issuer or regulator. A shared announcement adds evidence without duplicating volume. Hold if no suitable feed is approved. |

## E · Browser and discovery

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| E01 | Define restricted browser recipe runner | A03, B02 | Replay two date ranges against a test UI in clean sessions. Stop on changed label, forbidden host or unexpected file. |
| E02 | Onboard JMA daily temperatures | E01, D01 | Compare two station dates by hand. Carry quality flags and suppress incomplete degree-day totals. Support a permitted manual export. |
| E03 | Add LangGraph discovery and repair | D01, E01 | Demonstrate a new candidate and simulated layout change with test doubles. Persist decisions and stop at budget. No unattended activation. |
| E04 | Exercise end-to-end onboarding | E02, E03 | One reviewed recipe runs twice without model calls. Failed replay leaves the dataset paused, previous results visible and a repair case queued. |

## F · Japan pilot · v0.2.0

| ID | Issue | Needs | Acceptance test |
| --- | --- | --- | --- |
| F01 | Schedule jobs with Prefect | C04, D02, D05, E04 | Observe the planned runs for 14 days and explain every missed release, failure and unchanged check. |
| F02 | Build local analyst views | C04, D02, D04, E02 | Four views show coverage, dates, units, evidence and pending status. Export matches the CLI. |
| F03 | Run recovery and cost drill | F01, F02 | Restore database and artifacts in isolation, replay a failure, verify historical cutoffs and report actual storage, runtime and inference spend. |
| F04 | Publish pilot assessment locally | F03 | Fill the scorecard with measured results, document unmet targets and rank next-market candidates. Tag only when all required gates pass. |

## First pull request brief

Start with A01. Extend the starter CLI with a dependency lock, lint and test checks, and typed settings for a local data directory. Keep the existing plan check working. Include the test output and a short explanation of how to run it from a fresh clone. Leave live retrieval, model integration and database writes for their dependent issues.

## After the pilot

1. Extend Japanese customs history toward 2015 one year at a time. Track gaps and revisions. Benchmark with and without annual file caching.
2. Add one second country with the same four source cards. Compare reporting scope before producing cross-country charts.
3. Add power generation and nuclear availability, then terminal infrastructure and tenders. Use separate schemas for capacity, planned outages and realized output.
4. Test an import forecasting baseline only after vintage coverage is measured. Compare seasonal naïve forecasts against richer models in rolling time windows. Use only observations available at each forecast cutoff.
