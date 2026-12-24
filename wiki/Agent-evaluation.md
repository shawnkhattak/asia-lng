[[Research methods]] · [[Collector workflow]]

## When would an agent be worth using?

Compare the same tasks with and without agent assistance. Freeze inputs, permitted actions, time limits and scoring rules before evaluation. A faster run with an incorrect published quantity fails. The following thresholds are proposed decision rules, not measured findings.

| Experiment | Baseline | Proposed sample | Decision threshold | Status |
| --- | --- | --- | --- | --- |
| 001 · Source discovery | Timed manual search | Frozen source lists for four pilot questions, then a second language | Higher recall at equal or better precision within the same time | Planned |
| 002 · Browser export | Reviewed fixed script | Two stations × two periods plus changed labels and access restrictions | More exact exports across variants, no worse on stable forms, all required stops respected | Planned |
| 003 · PDF extraction | Fixed table parser | Held-out reports including a scan, changed units and ambiguous dates | More fully correct records with no increase in false approvals or review minutes | Planned |
| 004 · Event matching | Rule-based matcher | At least 20 reviewed items grouped by event, including translations and amendments | Better pairwise F1 at equal or higher precision, no extra volume from duplicates | Planned |
| 005 · Repair | Manual diagnosis | Renamed header, scale change, missing field and moved table | Lower median human minutes with at least as many verified recoveries and no unsafe publication | Planned |
| 006 · Transfer | Independently written local reader | Identical held-out releases for a second eligible market and the original regression set | Less engineering time at equal coverage and accuracy, no change to earlier accepted results | Planned |
| 007 · Overall cost | Maintained scripts | Matched ordinary and broken-source runs across eligible markets | Lower cost per validated release at equal or higher success and accuracy | Planned |

**Scoring.** Precision is correct matches divided by proposed matches. Recall is correct matches divided by reference matches. F1 is twice their product divided by their sum. Report undefined ratios and counts. Claim extraction has separate pilot targets of 95% precision and 90% recall on required fields. These are distinct from event matching.

Keep variants of the same event in one split. Include timeouts, abstentions, human corrections and rejected outputs. For cost, report direct spending and labor separately, then show sensitivity to a declared hourly rate. Report paired uncertainty by independent release or event. Treat ties, inadequate samples and uncertain improvements as inconclusive. Validate gains outside Japan before generalizing.

[Experiment protocols](https://github.com/shawnkhattak/asia-lng/blob/main/research/experiments.md) · [Pilot criteria](https://github.com/shawnkhattak/asia-lng/blob/main/docs/01-product.md)
