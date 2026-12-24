[[Home]] · [[Glossary]]

## Follow one number

Imagine a public table lists 100 tonnes from Australia and 300 from Qatar. A separate national table lists 400 tonnes for that month. The two sources agree. These numbers are fictional.

1. **Find the original.** Save the publisher, release date, file version and exact row or page where allowed.
2. **Read the heading.** Check the product, country role and unit. A number under “thousand yen” needs a different scale from one under “yen.”
3. **Verify the result.** Compare 100 + 300 with the national figure. If they disagree, keep the previous accepted version and review the difference.
4. **Preserve corrections.** A later release can remove one row. The two answers in [[Getting started]] show why the date of the question matters.
5. **Compare only matching records.** A second market may list where the shipment left port rather than where the gas originated. Keep those measures separate.

```mermaid
flowchart TD
  A["Publisher updates a table"] --> B["Read a monthly figure"]
  B --> C{"Scope, unit and total verified?"}
  C -->|No| D["Check the source with a reviewer"]
  D --> B
  C -->|Yes| E["Save a dated version"]
  E --> F["Answer a research question"]
  E -->|Later correction| A
```

## Why use an agent?

A stable table requires only a small program. If a publisher moves the table or changes a label, an agent could locate the replacement and propose how to read it. A reviewer checks the evidence. [[Agent evaluation]] explains how we will test whether this saves time without losing accuracy.

The demo already handles dated versions. Everything from fetching real reports to publishing comparisons is planned. Continue to [[System architecture]] for the technical design.
