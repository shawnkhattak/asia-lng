# 5 · Operations, safety and tests

## Initial deployment

Use one local worker, a persistent PostgreSQL volume and a private artifact directory. Bind the review UI to localhost. Keep secrets outside Git. Give download workers write access only to staging and permitted storage. Restrict accepted-table writes to the publication service. Grant analyst views read-only access. Avoid sending documents to hosted models unless separately approved.

| Source | Proposed check | Healthy result | Escalation |
| --- | --- | --- | --- |
| Customs | Check release listing daily around scheduled releases, otherwise weekly | New edition reconciles or listing unchanged | Two business days beyond official schedule |
| ANRE | Daily on Japanese weekdays | Digest unchanged or valid weekend total | Ten days without a new reference date |
| JERA | Every six hours if allowed | Index reachable and structurally valid | Two consecutive fetch failures, never silence alone |
| JMA | Daily after the prior day closes | Prior dates include valid flags | Two missing station-days |

These are adjustable operator defaults. Publisher limits and holidays take precedence. Apply one active job per dataset and a shared per-host limiter. Start with one request at a time and at least five seconds between requests per host, slower where required. Use conditional requests and avoid repeated downloads of large unchanged files. Separate last_checked, last_published and newest_observation.

## Failure decisions

| Symptom | Action | Recovery test |
| --- | --- | --- |
| Timeout or 5xx | Up to two retries with jitter and increasing delay | Only one accepted version |
| 429 | Respect Retry-After, pause host, defer job | No parallel retries |
| Access denied, login wall or challenge | Stop automation and record restriction | Use permitted manual file or alternate publisher |
| HTML returned for CSV, empty file or missing column | Quarantine and retain last accepted version | Replay changed fixture before resuming |
| Changed scale or unknown country code | Hold slice and show original labels | Approve dated mapping and replay |
| Large unexplained value change | Flag for review, compare release and control total | Preserve genuine market moves |
| Ambiguous translation or conflicting claim | Keep attributed candidates pending | Record evidence-backed decision |
| Partial write or worker loss | Restart from stored artifact and last committed slice | No duplicate rows or lost history |

## Browser and model boundaries

Run browser sessions in disposable contexts without personal accounts, private network access, local file access or inherited tokens. Allow only reviewed public hosts and download paths. Recheck redirects. Enforce size, timeout, MIME and decompression bounds. Treat downloaded files and all page text as untrusted. Ignore embedded instructions that ask for secrets, tool use or unrelated navigation. Never execute downloaded macros or generated code during ingestion. Avoid collecting personal data unrelated to market research.

Policy decisions are separate for viewing, automated access, retaining originals, external inference and redistribution. If storing a source is disallowed, keep only permitted metadata and flag reduced replayability. Exclude it from releases requiring full replay unless the scope changes. Keep full news text and raw government files out of the repository by default.

## Test matrix

- **Parser unit tests.** Synthetic alternate headers, quoted commodity codes, numeric separators, unknown flags, wide annual files, total rows, blank future months and scale changes. Compare literal sources to normalized fields.
- **Database tests.** Migrate an empty database, insert duplicates, simulate concurrent imports, crash just before publication, retry and check prior cutoffs. Use real PostgreSQL for transaction tests.
- **Source contract tests.** Use small synthetic reproductions for CI. Run permitted live smoke checks separately against allowlisted sites. Alert on structural changes before writing to production.
- **Document tests.** Two weekend dates, full-width numbers, misleading reference columns, a scanned page and an unreadable unit. A missing unit must block automatic publication.
- **Event tests.** Positive contract, non-contract, amended volume, conflicting report, duplicate translation, adversarial page text and unknown dates. Count a false populated field as a false positive and a missed supported field as a false negative. Match normalized values, units, roles and precision. Keep the evaluation set separate from tuning examples.
- **Graph tests.** Fake model and browser responses. Test a blocked domain, budget exhaustion, incorrect evidence, stale approval, resume after interruption and a repeated decision. No credentials in CI.

## Operator runbook

1. Inspect the failed run, latest successful period, exact rule, counts and last source version. Pause only the affected adapter if repeated or access-related.
2. Reproduce offline from the artifact. Determine whether the issue is upstream revision, extraction failure, mismatched scope or local mapping.
3. Add a minimal synthetic regression case, change the parser or mapping, and compare old versus proposed rows. Require review for scope changes, unexplained differences and release reordering.
4. Replay in dry-run mode, reconcile and publish an approved correction. Log the reason and affected downstream views. Verify the original cutoff still works. Resume the schedule.
5. If storage is lost, restore the database and matching allowed artifacts to an isolated instance. Check digest references, row counts, current and historical exports before switching back.

Back up the database and permitted artifact manifest daily, encrypt private backups and test a restore before the pilot tag. Target at most one day of lost local state and a four-hour recovery window, then measure the drill. Apply source-specific retention to originals and backups. Record time, bytes, API calls, tokens, costs, failures and accepted row counts per job. Benchmark the first month before sizing historical storage.

## Wiki updates

The wiki has its own Git history. Before publishing, compare the current wiki with the Markdown under wiki/ on main. Reconcile any direct edits into the repository first. Run python3 scripts/check.py, then obtain the reviewed revision with the following command.

```sh
git ls-remote https://github.com/shawnkhattak/asia-lng.wiki.git HEAD
```

Use Actions → Publish reviewed wiki → Run workflow on main and enter the full reviewed wiki commit hash. Publication stops if that revision has changed. The job updates named Markdown files, leaves other pages and the footer alone, and verifies the remote commit after a normal push. No scheduled or routine main-branch push publishes the wiki.
