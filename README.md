# Multi-Agent Framework for Open-Source Data Collection and Analysis of Asian LNG Markets

**Shawn Khattak**  
Energy Economics · International Trade · Applied Statistics · Artificial Intelligence

## Research Motivation

While researching liquefied natural gas (LNG) markets, I kept running into the same problem. Much of the data I needed was public, but putting it together meant going through each source by hand.

Take Japan. I can find monthly imports by country in customs tables, weekly inventories in Japanese government PDFs, and supply agreements in company announcements. Each source uses different dates, units, and reporting conventions.

I started this project to see how much of that work AI agents could handle reliably. I want to build a historical database where I can trace each figure back to the original publication and see how it changed over time.

## Research Scope

```mermaid
flowchart TD
    A["Asian LNG Markets"] --> B["Supply"] & C["Demand"] & D["Trade"] & E["External Factors"]
    B --> F["Production<br/>Infrastructure<br/>Disruptions"]
    C --> G["Power generation<br/>Consumption<br/>Inventories"]
    D --> H["Trade flows<br/>Shipping<br/>Contracts and pricing"]
    E --> I["Weather<br/>Geopolitics<br/>Macroeconomics"]
    classDef root fill:#bfdbfe,stroke:#60a5fa,color:#172554
    classDef supply fill:#bbf7d0,stroke:#4ade80,color:#052e16
    classDef demand fill:#fef3c7,stroke:#fbbf24,color:#451a03
    classDef trade fill:#ddd6fe,stroke:#a78bfa,color:#2e1065
    classDef external fill:#fecdd3,stroke:#fb7185,color:#4c0519
    class A root
    class B,F supply
    class C,G demand
    class D,H trade
    class E,I external
```

## Methodology

The proposed framework uses Python scripts for repeatable downloads and AI agents to find sources, interpret multilingual documents, and investigate changes to websites. Records that fail validation go to review before entering the database.

```mermaid
flowchart TD
    A["Source discovery"] --> B["Government statistics"] & C["Interactive portals"] & D["Reports and PDFs"] & E["News and events"]
    B & C & D & E --> F["Extract data and record sources"]
    F --> G["Translate labels and standardize units"]
    G --> H{"Do the records pass validation?"}
    H -->|Yes| I[("Research database")]
    H -->|No| J["Review source evidence"]
    J -->|Correct and recheck| G
    I --> K["Statistical analysis"] & L["Econometric modeling"] & M["Visualization"]
    classDef source fill:#dbeafe,stroke:#93c5fd,color:#172554
    classDef process fill:#fef3c7,stroke:#fbbf24,color:#451a03
    classDef output fill:#ccfbf1,stroke:#5eead4,color:#042f2e
    class B,C,D,E source
    class F,G,H process
    class K,L,M output
    style A fill:#ddd6fe,stroke:#a78bfa,color:#2e1065
    style I fill:#bbf7d0,stroke:#4ade80,color:#052e16
    style J fill:#fecdd3,stroke:#fb7185,color:#4c0519
```

## Research Objectives

- Measure how accurately agents extract figures, units, and dates from multilingual sources.
- Build a historical record of Asian LNG trade that preserves revisions to published data.
- Study how weather, power generation, and supply disruptions relate to changes in LNG imports.

## Development

The first goal is to reconcile 12 months of Japanese LNG imports by country of origin against official national totals. The current Python prototype lists four candidate sources and uses synthetic data to demonstrate how a correction affects a monthly total.

[Research wiki](https://github.com/shawnkhattak/asia-lng/wiki) · [Architecture](docs/02-architecture.md) · [Source catalog](catalog/japan.json) · [Milestones](https://github.com/shawnkhattak/asia-lng/milestones) · [Issues](https://github.com/shawnkhattak/asia-lng/issues)

<details>
<summary>Run the offline example and tests</summary>

Use Python 3.11 or later. No installation, credentials or network calls are required after cloning.

```sh
git clone https://github.com/shawnkhattak/asia-lng.git
cd asia-lng
export PYTHONPATH=src
python3 -m asia_lng sources
python3 -m asia_lng demo --as-of 2026-02-01
python3 -m asia_lng demo --as-of 2026-03-01
python3 -m unittest discover -s tests -v
python3 scripts/check.py
```

Both queries look at December 2025. The cutoff controls which approved version was available.

| Synthetic cutoff | Tonnes | Declared JPY | JPY per tonne |
| --- | ---: | ---: | ---: |
| February 1, 2026 | 400 | 30,000,000 | 75,000 |
| March 1, 2026 | 300 | 24,000,000 | 80,000 |

The correction removes one origin. Selecting a complete monthly version keeps the earlier result reproducible. Divide total value by total tonnes to weight each supplier by volume.

</details>
