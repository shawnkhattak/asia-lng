# Regional roadmap

[Milestones](https://github.com/shawnkhattak/asia-lng/milestones) · [Japan implementation backlog](06-backlog.md) · [Market interface](07-integration.md) · [Research protocols](../research/experiments.md)

## What to work on now

Begin with [Python tooling](https://github.com/shawnkhattak/asia-lng/issues/1) and [December 2025 customs verification](https://github.com/shawnkhattak/asia-lng/issues/2). Start the live source work only after reviewing the publisher's terms. The first deliverable is one reproducible Japanese import month. The next is twelve. Define the regional register and shared interface now. After the Japan pilot, market studies can proceed independently. H–K are parallel work packages, not successive eligibility gates.

| Stage | Target | Evidence needed |
| --- | --- | --- |
| A–C | Japanese trade · v0.1.0 | One manually checked month, then twelve reconciled months with correction history |
| D–F | Japan pilot · v0.2.0 | Reviewed inventory and contract records, station data, a recovery drill and 14 days of checks |
| G | Shared interface · v0.3.0 | Reusable interfaces, West and Central Asia review, and a qualified comparison market |
| H | South Korea case study · v0.4.0 | Twelve reconciled months and a report on what the framework could reuse |
| I | East Asia · v0.5.0 | Independent scope decisions for China and Taiwan |
| J | South Asia · v0.6.0 | India, Pakistan and Bangladesh assessed for revision, delivery and unit differences |
| K | Southeast Asia · v0.7.0 | Six markets assessed for trade direction, reporting start and missing data |
| L | Regional research · v1.0.0 | Reproducible eligible panel, evaluation report and limitations |

Versions are targets. Each issue links its prerequisites and evidence requirements. **priority/start** marks the two immediate tasks. **priority/next** marks framework and transfer work after the pilot. **priority/later** marks subsequent stages. A label never overrides a dependency.

## Coverage decisions

For every planned series record market, definition, earliest verified period, last confirmed release, missing months, permitted uses and disposition. Keep restricted or unavailable series visible as gaps. Close a feasibility issue with evidence of a blocker only when the issue explicitly allows it. An implementation or release that needs unavailable data remains blocked until a valid alternative or documented scope revision is approved.

Asia-wide coverage is a long-term goal. The case studies are examples. Use the [coverage policy](09-coverage.md) for every region. Reassess remaining Asian markets at each release using demand for the measure, primary-source access, historical depth and comparability. Track suppliers and customers outside Asia as partners in the corresponding direction. Treat any new supply-side dataset as a separate source review.

## Detailed work sequence


### [Milestone G](https://github.com/shawnkhattak/asia-lng/milestone/7)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [G01 · Define the market adapter contract](https://github.com/shawnkhattak/asia-lng/issues/26) | [#3](https://github.com/shawnkhattak/asia-lng/issues/3) | Document source identity, period, partner basis, scale and evidence in one typed interface. Reject a fixture missing its unit or reporting scope. |
| [G02 · Validate market manifests and source permissions](https://github.com/shawnkhattak/asia-lng/issues/27) | [#26](https://github.com/shawnkhattak/asia-lng/issues/26) | Test unknown hosts, pending permissions and conflicting dataset IDs. Confirm a disabled market schedules zero jobs. |
| [G03 · Move Japan-specific parsing behind the shared interface](https://github.com/shawnkhattak/asia-lng/issues/28) | [#26](https://github.com/shawnkhattak/asia-lng/issues/26), [#8](https://github.com/shawnkhattak/asia-lng/issues/8) | Compare old and new Japanese exports at two historical cutoffs. Require identical totals, origins and evidence links. |
| [G04 · Prove reuse with a synthetic second market](https://github.com/shawnkhattak/asia-lng/issues/29) | [#27](https://github.com/shawnkhattak/asia-lng/issues/27), [#28](https://github.com/shawnkhattak/asia-lng/issues/28) | Exercise a missing month, removed origin, correction and repeated run. Show no Japan-specific fallback and no changes to accepted Japanese rows. |
| [G05 · Benchmark discovery, browser exports and repair costs](https://github.com/shawnkhattak/asia-lng/issues/30) | [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Report failed attempts, manual minutes, exact-file success and cost per accepted release. Document which steps should remain deterministic. |
| [G06 · Define coverage](https://github.com/shawnkhattak/asia-lng/issues/55) | Start now | Record all Asian market roles and gaps. |
| [G07 · Test flow directions](https://github.com/shawnkhattak/asia-lng/issues/56) | #55 | Avoid counting a shipment twice. |
| [G08 · West and Central Asia](https://github.com/shawnkhattak/asia-lng/issues/57) | #55 | Distinguish eligible supply from pipeline-only records. |
| [G09 · Qualify a comparison market](https://github.com/shawnkhattak/asia-lng/issues/58) | #25, #29, #55, #56 | Reconcile an independent second market and explain omissions. |

### [Milestone H](https://github.com/shawnkhattak/asia-lng/milestone/8)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [H01 · Review Korean LNG import sources and definitions](https://github.com/shawnkhattak/asia-lng/issues/31) | [#25](https://github.com/shawnkhattak/asia-lng/issues/25), [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Record permitted uses, update lag, partner definition and native labels. Confirm physical mass and exclude pipeline gas before activating collection. |
| [H02 · Reconcile one Korean import month](https://github.com/shawnkhattak/asia-lng/issues/32) | [#31](https://github.com/shawnkhattak/asia-lng/issues/31) | Manually verify two partners and reconcile the national total. Quarantine a wrong-scale fixture and show idempotent replay. |
| [H03 · Backfill twelve Korean months and test revisions](https://github.com/shawnkhattak/asia-lng/issues/33) | [#32](https://github.com/shawnkhattak/asia-lng/issues/32) | Produce a twelve-month control report and record missing or suppressed cells. Demonstrate an older cutoff after correction without changing Japanese outputs. |
| [H04 · Measure transfer from Japan to South Korea](https://github.com/shawnkhattak/asia-lng/issues/34) | [#33](https://github.com/shawnkhattak/asia-lng/issues/33) | Compare effort by discovery, parsing, validation and review. Publish a field-level comparison and hold only the affected comparisons until unresolved assumptions are addressed. |

### [Milestone I](https://github.com/shawnkhattak/asia-lng/milestone/9)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [I01 · Map Chinese LNG trade releases](https://github.com/shawnkhattak/asia-lng/issues/35) | [#25](https://github.com/shawnkhattak/asia-lng/issues/25), [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Map local codes, currencies and monthly versus cumulative quantity columns. Record two checked origin rows and independent control evidence or document an access gap. |
| [I02 · Map Taiwan LNG trade releases](https://github.com/shawnkhattak/asia-lng/issues/36) | [#25](https://github.com/shawnkhattak/asia-lng/issues/25), [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Check two origins and reconcile one month at matching revision status. Keep separate any receipts reported only by a utility. |
| [I03 · Validate East Asia adapters and historical coverage](https://github.com/shawnkhattak/asia-lng/issues/37) | [#35](https://github.com/shawnkhattak/asia-lng/issues/35), [#36](https://github.com/shawnkhattak/asia-lng/issues/36) | Replay the Japan reference and any available Korean controls and document excluded markets. Verify missing quantities remain null throughout the export. |
| [I04 · Release the East Asia comparison matrix](https://github.com/shawnkhattak/asia-lng/issues/38) | [#37](https://github.com/shawnkhattak/asia-lng/issues/37) | Expose actual member months and the effect of missing origin detail. Block a regional calculation that mixes consignment with origin. |

### [Milestone J](https://github.com/shawnkhattak/asia-lng/milestone/10)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [J01 · Separate preliminary and revised Indian import series](https://github.com/shawnkhattak/asia-lng/issues/39) | [#25](https://github.com/shawnkhattak/asia-lng/issues/25), [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Trace a preliminary observation to a revision or mark the earlier vintage unavailable. Test a fiscal-year boundary and prevent double counting. |
| [J02 · Audit Pakistan LNG trade and tender evidence](https://github.com/shawnkhattak/asia-lng/issues/40) | [#39](https://github.com/shawnkhattak/asia-lng/issues/39) | Document how requested, awarded and delivered volumes differ. Show that a tender without delivery evidence adds zero observed trade rows. |
| [J03 · Audit Bangladesh LNG units and coverage](https://github.com/shawnkhattak/asia-lng/issues/41) | [#39](https://github.com/shawnkhattak/asia-lng/issues/39) | Require a published conversion basis before deriving tonnes. Test missing conversion information and retain the native observation. |
| [J04 · Reconcile eligible South Asian monthly histories](https://github.com/shawnkhattak/asia-lng/issues/42) | [#40](https://github.com/shawnkhattak/asia-lng/issues/40), [#41](https://github.com/shawnkhattak/asia-lng/issues/41) | Report controls, revisions, unconverted measures and uncovered months. Require reproducible monthly results for each included series. |

### [Milestone K](https://github.com/shawnkhattak/asia-lng/milestone/11)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [K01 · Distinguish Singapore imports from re-exports](https://github.com/shawnkhattak/asia-lng/issues/43) | [#25](https://github.com/shawnkhattak/asia-lng/issues/25), [#29](https://github.com/shawnkhattak/asia-lng/issues/29) | Test a re-export and a transit record against gross imports. Publish separate flow totals and a coverage note. |
| [K02 · Validate Thailand LNG receipts and customs scope](https://github.com/shawnkhattak/asia-lng/issues/44) | [#43](https://github.com/shawnkhattak/asia-lng/issues/43) | Verify units and identify publication lags for one overlapping month. Prevent a terminal subtotal being added to a national figure. |
| [K03 · Separate import and export series for Indonesia and Malaysia](https://github.com/shawnkhattak/asia-lng/issues/45) | [#44](https://github.com/shawnkhattak/asia-lng/issues/44) | Test identical partner and period with opposite flows. Verify direction survives aggregation without silent netting. |
| [K04 · Identify reporting gaps in Vietnam and the Philippines](https://github.com/shawnkhattak/asia-lng/issues/46) | [#45](https://github.com/shawnkhattak/asia-lng/issues/45) | Mark pre-coverage months and reporting interruptions explicitly. Reject any fill operation that converts an unknown month into a zero. |
| [K05 · Build the Southeast Asian coverage release](https://github.com/shawnkhattak/asia-lng/issues/47) | [#46](https://github.com/shawnkhattak/asia-lng/issues/46) | Publish the inclusion matrix, flow controls and source limitations. Repeat a fixed-membership comparison and flag any change in composition. |

### [Milestone L](https://github.com/shawnkhattak/asia-lng/milestone/12)

| Issue | Depends on | Evidence |
| --- | --- | --- |
| [L01 · Freeze a reproducible regional research sample](https://github.com/shawnkhattak/asia-lng/issues/48) | [#58](https://github.com/shawnkhattak/asia-lng/issues/58) | Record manifest hashes, versions and a missingness report. Rebuild the same rows from a clean run and compare totals. |
| [L02 · Estimate changes in LNG supplier concentration](https://github.com/shawnkhattak/asia-lng/issues/49) | [#48](https://github.com/shawnkhattak/asia-lng/issues/48) | Check single-supplier and equal-share fixtures and bound withheld volumes. Report changes alongside coverage and sensitivity to exclusions. |
| [L03 · Study weather and monthly import volumes](https://github.com/shawnkhattak/asia-lng/issues/50) | [#48](https://github.com/shawnkhattak/asia-lng/issues/48) | Test alternate stations and report incomplete-month exclusions. Report uncertainty and distinguish descriptive associations from causal effects. |
| [L04 · Evaluate an import forecast against seasonal persistence](https://github.com/shawnkhattak/asia-lng/issues/51) | [#48](https://github.com/shawnkhattak/asia-lng/issues/48) | Compare identical months using absolute error in tonnes and report sample size. If vintages are inadequate document the limitation and withhold real-time performance claims. |
| [L05 · Evaluate extraction and duplicate detection on held-out reports](https://github.com/shawnkhattak/asia-lng/issues/52) | [#49](https://github.com/shawnkhattak/asia-lng/issues/49), [#50](https://github.com/shawnkhattak/asia-lng/issues/50), [#51](https://github.com/shawnkhattak/asia-lng/issues/51) | Report field errors by language, duplicate metrics and disagreement examples. Publish the seven-experiment scorecard including failed cases. |
| [L06 · Prepare the regional research release and replication guide](https://github.com/shawnkhattak/asia-lng/issues/53) | [#52](https://github.com/shawnkhattak/asia-lng/issues/52) | Reproduce the tables independently and verify distribution permissions. Record exclusions and release approval before proposing the v1.0.0 tag. |
