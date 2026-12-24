[[System architecture]] · [[Country integration]]

## What happens when a collector breaks?

Suppose a report switches from tonnes to thousands of tonnes. An unchanged numeric column could produce a thousandfold error. The planned response keeps unverified records away from published results.

```mermaid
flowchart TD
  A["Collection fails"] --> B["Quarantine the affected release"]
  B --> C{"Diagnose the failure"}
  C -->|Access restricted| D["Stop and review permitted alternatives"]
  C -->|Temporary outage| E["Limited retry"]
  C -->|Layout or unit changed| F["Agent proposes a mapping"]
  F --> G{"Human review"}
  G -->|Reject| H["Keep on hold"]
  G -->|Approve| I["Run regression tests"]
  I -->|Failed| H
  I -->|Passed| J["Re-run the affected month"]
  E --> J
  J --> K{"All checks pass?"}
  K -->|Yes| L["Publish one complete version"]
  K -->|No| H
```

The operator should see the date of the last accepted release even when today’s check failed. Keep a rejected proposal with the failed rule and reason. A human can propose a correction without an agent.

## Source onboarding and pull request checklist

- [ ] Record the publisher, allowed uses, review date, schedule and manual fallback.
- [ ] Prefer a documented download. Use an interactive form only when permitted and needed.
- [ ] Document local headers, product scope, partner meaning, currency and multiplier.
- [ ] Include synthetic examples for a valid release, unexpected unit, withheld cell and revision.
- [ ] Check two rows manually. Reconcile any reported total against an independent table for the same edition.
- [ ] Replay twice, simulate interruption, and compare the earlier cutoff. Show no duplicate published rows.
- [ ] Include test results, data impact and rollback instructions. Exclude credentials and private files.
- [ ] Keep scheduling disabled pending review.

[Source issue template](https://github.com/shawnkhattak/asia-lng/blob/main/.github/ISSUE_TEMPLATE/source.md) · [Operations](https://github.com/shawnkhattak/asia-lng/blob/main/docs/05-operations.md)
