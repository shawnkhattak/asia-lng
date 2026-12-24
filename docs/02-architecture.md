# 2 · Architecture and agent workflows

The [market integration specification](07-integration.md) defines the boundary between local data sources and shared validation. Define shared interfaces during the Japan pilot. Source readers own local conventions. The offline markets module reads multiple catalogs and isolates trade scopes. Automated collection remains planned.

## Two paths into one evidence store

```mermaid
flowchart TD
  A["Approved catalog"] --> B["Scheduled Python adapter"]
  B --> C["Capture source version"]
  C --> D["Parse and normalize"]
  D --> E{"Checks passed?"}
  E -->|Yes| F["Publish atomic release"]
  E -->|No| G["Hold for review"]
  F --> H["PostgreSQL views and CSV"]
  I["Discovery or site change"] --> J["LangGraph investigation"]
  J --> K["Proposed adapter and tests"]
  K --> L{"Reviewer accepts?"}
  L -->|Yes| A
  L -->|No| G
  C --> M["Extract event claims"]
  M --> G
  G -->|Approved evidence| D
```

## Proposed production tree

Create modules when their first issue starts. The starter includes an offline CLI, synthetic example and tests.

| Path | Responsibility |
| --- | --- |
| src/asia_lng/cli.py | Thin command layer, dates and output paths |
| src/asia_lng/catalog/ | Typed source manifests, activation and policy checks |
| src/asia_lng/countries/&lt;market&gt;/ | Source readers, native labels and versioned codebooks. Japan is the initial example. |
| src/asia_lng/acquire/ | HTTP, browser, file validation and storage |
| src/asia_lng/domain/ | Decimal quantities, units, country mappings, event schemas |
| src/asia_lng/quality/ | Structural checks, reconciliation, exceptions |
| src/asia_lng/db/ | SQLAlchemy repositories, staging and publication transactions |
| src/asia_lng/flows/ | Prefect schedules, bounded retries, locks and run records |
| src/asia_lng/agents/ | Discovery, browser planning, claim extraction and repair graphs |
| src/asia_lng/views/ | Versioned SQL queries and CSV exports |
| migrations/ | Alembic schema changes, constraints and views |
| tests/ | Synthetic fixtures, parser tests, database integration and replay |
| apps/review/ | Local Streamlit review and analyst screens |
| deploy/ | Docker Compose for PostgreSQL, worker and optional local UI |

## Minimum stack and boundaries

Use Python 3.12, uv with a committed lock file, Pydantic for input contracts, HTTPX for downloads, the standard CSV reader or Polars for tables, PostgreSQL with SQLAlchemy and Alembic for persistence, pytest and Ruff. Keep PDFs, Playwright, Prefect, LangGraph and Streamlit in optional dependency groups until needed. Start with local file storage behind a small interface. Add object storage for multiple workers, PostGIS for spatial queries or pgvector for semantic retrieval only when justified.

A CLI invocation and a scheduled job call the same domain function. Prefect owns when a job runs, retries and concurrency. LangGraph owns multi-step decisions and review checkpoints. The database owns which records were accepted. Use one retry owner for each failure class. Never schedule a second refresh inside the graph.

## Adapter contract

| Operation | Input | Output and invariant |
| --- | --- | --- |
| discover | approved descriptor, date interval, watermark | ReleaseRef list with source key, edition, period hints and approved URLs. No database writes. |
| acquire | ReleaseRef, policy, transport | ArtifactRef with final URL, retrieval time, media type, digest, size and storage key. Check redirects against policy. |
| parse | stored artifact, parser version | Source rows with literal values, units, flags and stable locators. Runs offline. |
| normalize | source rows, dated mappings | Typed facts or explicit unresolved mappings. Deterministic. |
| validate | candidate partition, reference totals | Issues with rule ID, severity, affected rows and evidence. |
| publish | accepted partition, run ID | Release ID and counts in one transaction. Replays return existing publication or a logged no-op. |

Use a manifest to bind source IDs to a fixed registry of Python adapters. Configuration cannot execute code. Return artifact IDs between steps instead of passing whole files to models. Test parsers independently of the browser.

## Where an agent earns its keep

**Discovery.** Given a country, metric, date range and local terms, propose primary publishers, compare coverage and identify an existing feed before suggesting a new one. Return ranked URLs with publisher, evidence, language, cadence, likely format and unknowns. A person approves domains and permitted activities before collection. Duplicate URL aliases must resolve to the same dataset ID.

**Browser planning.** In a disposable, isolated session inspect the permitted public UI. Try semantic controls and visible text before vision. Return a declarative recipe containing allowed actions, input parameters, expected columns and exit checks. Replay in a new context against two date ranges. A maintainer reviews the recipe and any code change. Routine collection uses the reviewed recipe. A blocked or login-only site becomes a manual or unavailable source.

**Document and news extraction.** Extract text and tables first. Pass only relevant passages with stable line or page references to a schema-constrained model. Store source-language spans separately from translations. Validate every number, date, company and unit against evidence. Require a reviewer before publication. A manual form supports the same contract without a model.

**Repair.** On schema drift, compare the last passing sample with the new artifact. Propose a changed selector or field mapping, explain the difference and attach regression examples. Run on fixtures in isolation. The agent cannot merge, deploy or write directly to accepted tables.

## LangGraph implementation specification

Use a durable checkpoint keyed by investigation ID. Suggested state fields are task kind, dataset ID, policy version, source version IDs, candidate URLs, recipe version, attempts, budget remaining, evidence refs, draft, validation errors, reviewer decision and final disposition. Store no cookies, credentials or raw documents in state.

1. Load policy and persisted state. Reject unknown task types. Check whether this task and input digest already have a decision.
2. Route to discovery, planning, claim extraction or repair. Permit only tools appropriate to that task. Treat page text as untrusted data.
3. Validate structured output and evidence. Allow one corrective attempt with explicit errors. Default investigation limits are 10 pages, 2 model calls and 5 minutes. Paid calls default to disabled.
4. Checkpoint before human review. Bind the decision to the exact input and proposal hashes. If either changes, invalidate approval. On rejection retain the reason. On timeout leave the task pending.
5. Resume with the same investigation ID. Send an approved draft to normal validation or a recipe to code review. Write a unique action receipt so replay after a crash cannot apply a decision twice.

Reference material for implementation: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) and [persistence](https://docs.langchain.com/oss/python/langgraph/persistence).

## Proposed command contract

These commands are acceptance targets for future issues. See the README for the current offline commands.

```sh
asia-lng sources inspect jp_customs_import
asia-lng ingest jp_customs_import --file sample.csv --period 2025-12 --dry-run
asia-lng refresh jp_customs_import --period 2025-12
asia-lng backfill jp_customs_import --from 2025-01 --to 2025-12
asia-lng export trade --as-of 2026-12-01T00:00:00Z --out trade.csv
asia-lng review list --status pending
asia-lng replay --run RUN_ID --dry-run
```

Dry runs may store private diagnostic files but cannot advance watermarks or change published data. Return distinct exit codes for success, held for review, source unavailable and internal failure.
