[[How it works]] · [[Glossary]] · [[Collector workflow]]

## What exists today?

| Capability | Status | Evidence |
| --- | --- | --- |
| Read local source catalogs | Implemented | [Catalog reader](https://github.com/shawnkhattak/asia-lng/blob/main/src/asia_lng/markets.py) and four disabled Japan candidates |
| Select a complete version at a cutoff | Implemented | [Demo](https://github.com/shawnkhattak/asia-lng/blob/main/examples/trade.json) and [[Getting started]] |
| Isolate markets, currencies and partner definitions | Tested with fictional inputs | [Tests](https://github.com/shawnkhattak/asia-lng/blob/main/tests/test_markets.py) |
| Download, translate, reconcile and review real releases | Planned | No automated source is enabled |
| Database, scheduled jobs, AI agents and research results | Planned | No live regional series yet |

## How a public report would become a record

```mermaid
flowchart TD
  A["Approved source"] --> B["File or public form"]
  B --> C["Private original and release ID"]
  C --> D["Local reader extracts text and tables"]
  D --> E["Shared unit and scope checks"]
  E --> F{"Evidence and totals agree?"}
  F -->|Yes| G[("PostgreSQL versions")]
  F -->|No| H["Reviewer checks original beside draft"]
  H -->|Corrected| E
  H -->|Unresolved| I["Hold and show last accepted date"]
  G --> J["Export comparable observations"]
```

For a utility PDF, the reader would locate the weekend row and its unit. A reviewed conversion turns ten-thousands of tonnes into tonnes. The evidence still points to the original page. For trade, the check also compares the sum of origins against a national total.

**Private storage.** Where permitted, store unchanged originals by content hash outside Git. A fetch records the URL, retrieval time, media type and release. Identical bytes can share a file. A changed report at the same URL gets a new version. Record any retention limits and loss of replayability.

**Human review.** The planned interface shows the original cell or passage, proposed value, previous value, unit, difference and failed rule side by side. A reviewer can correct, accept or reject with a reason. Changes invalidate stale approvals. Only a complete validated version becomes visible.

## Planned tools

| Tool | Job |
| --- | --- |
| Prefect | Schedule approved jobs and limit retries |
| Python and Playwright | Read published files or use a reviewed public browser form |
| LangGraph | Coordinate source discovery, document interpretation and proposed repairs |
| PostgreSQL | Preserve accepted versions and support historical queries |

[Architecture](https://github.com/shawnkhattak/asia-lng/blob/main/docs/02-architecture.md) · [Operations](https://github.com/shawnkhattak/asia-lng/blob/main/docs/05-operations.md)
