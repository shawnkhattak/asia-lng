# Multi-Agent Framework for Open-Source Data Collection and Analysis of Asian LNG Markets

**Shawn Khattak**

[Wiki](https://github.com/shawnkhattak/asia-lng/wiki) · [Quick start](https://github.com/shawnkhattak/asia-lng/wiki/Getting-started) · [Architecture](docs/02-architecture.md) · [Research](research/README.md) · [Milestones](https://github.com/shawnkhattak/asia-lng/milestones)

## Research Motivation

While researching LNG markets, I've found that a significant amount of information is publicly available but often difficult to collect and work with. Government agencies, customs authorities, and energy companies publish data across different platforms, languages, and reporting formats.

Some of the most useful information is buried in historical statistical tables, monthly PDF reports, and domestic publications that require considerable manual effort to retrieve.

I started this project to explore whether a system of AI agents could automate this process and consolidate these sources into a structured database for economic research.

## Japan as the first case study

The goal is to build a framework for studying liquefied natural gas markets across Asia. I'm starting with one question about Japan. **How much LNG did Japan import each month, from which countries, and at what average declared value per tonne?**

The first test is to match 12 months of imports by origin to Japan’s published national totals. The planned workflow uses Python for recurring downloads and agents to investigate changes in the source.

```mermaid
flowchart LR
    A["Japan Customs CSV"] --> B["Extract tonnes and yen by origin"]
    B --> C{"Totals match?"}
    C -->|Yes| D[("Monthly trade history")]
    C -->|No| E["Investigate and review"]
    E -->|Recheck| B
    style A fill:#dbeafe,stroke:#60a5fa,color:#172554
    style D fill:#dcfce7,stroke:#4ade80,color:#14532d
    style E fill:#fef3c7,stroke:#fbbf24,color:#78350f
```

**Current status** · The offline Python prototype demonstrates revisions using synthetic data. After the Japan pilot, South Korea will test how much of the framework transfers to a second market. [Regional roadmap](docs/08-roadmap.md)
