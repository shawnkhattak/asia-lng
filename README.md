# Multi-Agent Framework for Open-Source Data Collection and Analysis of Asian LNG Markets

**Shawn Khattak**

[Wiki](https://github.com/shawnkhattak/asia-lng/wiki) · [Run the demo](wiki/Getting-started.md) · [Research](research/README.md) · [Roadmap](wiki/Regional-roadmap.md)

## Why I started this

I wanted to answer a simple question. **How much liquefied natural gas (LNG) does each Asian market buy and sell, and how does that change over time?**

Much of the information is public, but it’s scattered across customs tables, government PDFs and company announcements in different languages. I’m exploring how AI agents can help find and interpret those sources while keeping every figure traceable to the original report.

## How it fits together

Each source needs its own reader. The plan is to use the same checks and database across Asia.

```mermaid
flowchart LR
    A["Customs tables"] --> C["Read local formats"]
    B["Reports and news"] --> C
    C --> D["Check units, dates and sources"]
    D --> E["Compare compatible records"]
    D --> F["Review discrepancies"]
    style C fill:#dbeafe,color:#172554
    style D fill:#fef3c7,color:#78350f
    style E fill:#dcfce7,color:#14532d
```

**Japan is the first test.** I’ll check whether imports by country of origin add up to the national total, first for one month and then for a year.

**Today** the Python prototype runs offline with synthetic data. Live collection, AI agents and the regional database are planned.
