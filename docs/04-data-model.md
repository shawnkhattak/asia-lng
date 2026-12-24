# 4 · Data model and query contracts

## A single fact should be explainable

An analyst selecting an origin row can follow it to a published month, the parser and mapping version, the original release, the row and month column, and the publisher. A number extracted by a model also links to the evidence span and a review decision. Use append-only history for facts and review decisions. Keep current state as a view.

| Proposed relation | Grain and important columns | Constraint |
| --- | --- | --- |
| catalog.dataset | One approved or candidate feed, ID, country, policy, owner, cadence, enabled | Stable text ID and versioned manifest |
| ops.run | One attempted job, dataset, period range, trigger, code SHA, times, status, counters | Unique run ID, retries link to parent |
| raw.blob | One distinct file, SHA-256, size, storage key, media type | Digest primary key, private location |
| raw.release | Publisher edition, dataset, origin URL, digest, label, published date, precision, first seen | Unique dataset, edition key and digest |
| raw.fetch | One retrieval, run, release, URL, retrieved_at, HTTP outcome | Unchanged checks still recorded |
| ref.partner | Source code, name, ISO mapping, effective dates, scope | Non-overlapping validity per source code |
| ref.entity_alias | Entity ID, local name, language, type, validity, evidence | Ambiguous matches go to review |
| core.partition_version | One complete dataset slice, period, scope, release, build ID, approved_at, sequence, supersedes | Sequence unique within dataset, period and scope |
| core.evidence | Release ID, page or row, column or span, original unit and literal, permitted excerpt | Stable locator within release |
| trade.partner_flow | Partition, reporter, commodity, flow, partner, partner basis, tonnes, value_local, currency, valuation basis and evidence IDs | Unique partition, reporter, flow, product, partner basis and partner |
| trade.control | Partition, comparison release, reported totals, differences, tolerance and sign-off | One approved control per partition |
| energy.stock | Partition, reference date, coverage ID, tonnes, evidence ID | Unique partition, date and coverage |
| weather.daily | Partition, local day, station, temperature, quality, evidence ID | Unique partition, day and station |
| news.document | Release, language, canonical URL, published date and title | Preserve multiple versions per URL |
| news.event | Stable event ID, type, related event, canonical organization roles | Link to one or more documents through claims |
| news.claim | Event ID, field, typed value, unit, precision, source evidence, extraction version, decision | Unique event, field, evidence and extraction version |
| ops.issue | Run, rule, severity, scope, actual, expected, state | Held records cannot enter current views |
| ops.decision | Reviewer, timestamp, input hash, action, reason, superseded decision | Immutable audit history |

Use NUMERIC for measurements and money, ISO currency codes, DATE for local observation days and TIMESTAMPTZ for known instants. Use the first day of the month as period_start for monthly data. Keep publication dates of unknown time as dates. Preserve both precision and timezone. Distinguish zero, withheld, unavailable, missing and invalid. A suppressed amount cannot enter a silently incomplete national ratio.

## Versioning and atomic publication

1. Stage the entire slice, including control references. A trade slice is one reporter, product, flow, partner basis, valuation basis, currency and month across all partners. One annual release can supply twelve slices.
2. Compute a build identity from source release IDs, slice key, parser version, mappings and validation policy. Reprocessing the same build is a no-op. Compare a sorted normalized payload to avoid publishing spurious changes. Retain changed source metadata and status even if numeric values match.
3. Lock the slice. Reject stale editions arriving out of order. When edition order is unclear, hold for review. A late download is not automatically newer evidence. Record whether a change corrects a publisher figure or fixes local processing.
4. In one transaction insert the accepted version, evidence references, all detail rows, control results and the successful slice watermark. Commit only after checks pass. A failed batch leaves the last approved picture available. A missing origin in a replacement requires a completeness check.
5. Select a complete version before joining origin rows. Row-by-row latest selection can accidentally retain a removed origin. Use the same rule for rollbacks by approving a new version that restores earlier evidence.

## What was known when?

Default to **system as-of** using approval time. This answers what this installation could actually have shown then. A later backfill cannot populate an earlier system cutoff. A separate publisher-as-of view needs trustworthy historical publication records for each vintage. Exclude unknown dates and date-only releases from intraday claims. Never assign a fixed annual file to its observation month as its release date.

Illustrative PostgreSQL query for the system view after migrations are implemented. Bind dataset, scope and cutoff. Scope fixes one reporter, product, flow, partner definition, currency and valuation basis. Incomplete releases are excluded upstream.

```sql
WITH chosen AS (
  SELECT DISTINCT ON (dataset_id, scope, period_start)
         id, dataset_id, scope, period_start
  FROM core.partition_version
  WHERE dataset_id = :dataset AND scope = :scope
    AND approved_at <= :cutoff
  ORDER BY dataset_id, scope, period_start, approved_at DESC, sequence DESC
)
SELECT c.period_start, c.id AS version_id, sum(t.tonnes) AS tonnes,
       t.currency, sum(t.value_local) AS value_local,
       sum(t.value_local)::numeric / nullif(sum(t.tonnes), 0) AS local_per_tonne
FROM chosen c JOIN trade.partner_flow t ON t.partition_id = c.id
GROUP BY c.period_start, c.id, t.currency
HAVING count(*) = count(t.tonnes) AND count(*) = count(t.value_local)
ORDER BY c.period_start;
```

The national unit value divides total declared value by total tonnes. Never average the individual suppliers' prices. A partner share uses the same month's eligible tonnes. Record missing baselines for growth calculations. Avoid FX and heat-content assumptions in v0.1.

## Worked acceptance case

The [synthetic input](../examples/trade.json) has two releases for the same observation month. In the first, 100 tonnes at 60,000 JPY/t and 300 at 80,000 JPY/t give 400 tonnes, 30 million JPY and 75,000 JPY/t. The simple mean would incorrectly give 70,000. A correction removes one origin and replaces the partition with 300 tonnes worth 24 million JPY. An earlier cutoff must still yield 400 tonnes. These invented numbers exercise arithmetic and version choice only.

## Event identity and competing reports

An article is a document. An event is a market occurrence. A claim is one attributed statement about that occurrence. Resolve aliases against a dated dictionary. Propose matches using event type, parties and roles, contract identifiers, dates and quantity ranges. Never merge solely on a similar headline. If parties sign two agreements on the same day, preserve them until reviewed.

For a bilingual press release plus a press recap, expect three documents, one event and multiple pieces of evidence. An amendment is a linked event, not another full contract volume. If quantities disagree, expose both claims and flag the field as disputed until a reviewer records a choice. Preserve forecasts and realized observations as separate types. Never add MTPA commitments to observed monthly tonnes.
