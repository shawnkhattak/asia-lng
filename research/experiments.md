# Seven evaluation protocols

## Before collecting scores

Freeze the study version, allowed sources, test dates, expected fields, definitions, stopping rules and budgets. Keep a dated benchmark manifest. Separate development examples from held-out cases by release family, layout and underlying event. Keep translations and syndicated copies together. Have a reviewer verify each reference answer against its original locator. Record disagreements and how they were resolved.

Run matched tasks with the same inputs, restrictions and validation code. Alternate run order and record cache status. Use archived permitted files or local simulations for repeatable failure tests. Record model, prompt version, tool versions, time and any randomness settings. Report sample sizes, missing observations, manual work and failures for each method. These protocols contain no measured results.

## EXP-001 · Source discovery

Freeze a manually curated list of unique primary datasets for the four Japan questions. Compare an agent search with a documented manual search using the same language and time budget. Count mirrors only once. Precision is relevant unique hits divided by all proposed unique hits. Recall is known eligible hits divided by eligible benchmark items. Review credible new finds separately and update the next benchmark version. This measures recall against the list, not the entire web.

## EXP-002 · Interactive exports

Use the same approved form tasks for a human-authored recipe and an agent-assisted workflow. Include two periods, two stations, a changed label, an unexpected export and a restricted destination. For eligible tasks require the correct site, period, station, unit and values. Report exact success per attempt and retries. Score correct stops on restricted cases separately. Any unauthorized navigation blocks activation.

## EXP-003 · Japanese inventory PDFs

Compare plain extraction with assisted extraction using the same permitted documents. Label current weekend date, utility scope, displayed quantity, scale and page. Include a conflicting prior-year column, full-width digits, a scanned page and an ambiguous unit. Report exact record accuracy, per-field errors and review referrals separately. A correct number with the wrong scale fails the record.

## EXP-004 · News deduplication

Group documents by verified event. Include independent agreements signed on the same date, language variants, amendments and recaps. Hold out at least 20 reviewed items for the Japan pilot, with positive and negative pairs. Compare a deterministic matcher with an assisted matcher. Count correct merges, false merges and missed merges. Report precision, recall and F1 alongside affected volume. Evaluate extracted claim fields separately using the [pilot criteria](../docs/01-product.md).

## EXP-005 · Repair after a source change

Replay a renamed header, changed scale, missing column and altered page structure against the last accepted version. Compare manual diagnosis with agent proposals. Start the clock at the first failed check and stop after a reviewer accepts a successful replay. Record elapsed time, human minutes, proposals rejected, unresolved cases and incorrect publications. Keep unresolved attempts in the denominator and report their time limits.

## EXP-006 · Country transfer

Freeze the Japan code revision and export hashes before adding the independently selected comparison market. Log engineering time separately for source review, mapping, tests, common code and operations. Count unchanged shared components against a predeclared inventory. Explain every core change, including any change to the database. Compare pre- and post-transfer Japanese outputs at two cutoffs. A single transfer is evidence about one market pair.

## EXP-007 · Cost of assisted collection

Pair normal refreshes and broken-source tasks. Compare a scripted baseline maintained by a person with the same scripts plus agent assistance. Separate initial setup from recurring work. Count requests, runtime, inference charges, storage and review minutes, including failed attempts. Report direct spend per validated release and labor minutes per release separately. If there are no accepted releases, report the cost and zero successes rather than a ratio.

## Regional validity

Use the [proposed decision thresholds](../wiki/Agent-evaluation.md). Repeat the discovery, document and event tasks in another source language. Record the sampling frame, excluded sources and separate results by market, language, reporting system and source type. Test an exporter or hub independently of the importer comparison. Do not extrapolate one pair to all of Asia.

## Reporting form

| Field | Record for each attempt |
| --- | --- |
| Identity | Experiment, task ID, split, dataset, source version and method |
| Context | Code revision, configuration, model version, instructions, budget and permissions |
| Result | Expected and observed output references, quality decisions, abstentions and discrepancy class |
| Resources | Start, end, retries, requests, inference, human minutes and currency |
| Review | Decision, reason, reviewer role, corrections and approval time |

Report paired differences and uncertainty where sample size permits. Resample independent release or event groups rather than individual rows from the same document. Mark undefined metrics explicitly. Never choose a winning method on speed alone if its published data fail validation.
