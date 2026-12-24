# Where does Asia’s LNG come from, and where does it go?

This project aims to turn public records about liquefied natural gas (LNG) into comparable data on what Asian markets buy, sell and store.

A customs office may report tonnes imported in a month. A utility might publish a weekend inventory in a PDF. Both matter, but adding them together would count different things. The framework keeps the meaning and source of each figure visible.

| Works today | In progress | Planned |
| --- | --- | --- |
| Offline Python demo, revision history and tests with fictional markets | Japan pilot design, source review and shared data definitions | Live downloads, agent-assisted extraction, PostgreSQL and regional comparisons |

## Choose your path

- **I want to understand the project.** Start with [[How it works]] and the [[Glossary]].
- **I want to run it locally.** Follow [[Getting started]] and check two answers against the example.
- **I want to add a source or market.** Read [[Country integration]], then the [[Collector workflow]] checklist.

## The plan in one picture

```mermaid
flowchart LR
    A["Local reports"] --> B["Read figures and units"]
    B --> C{"Comparable?"}
    C -->|Yes| D["Compare markets"]
    C -->|No| E["Keep separate and explain why"]
```

Japan is the first test. We will check a month of imports by origin against an official national total, then repeat for a year. The [[Regional roadmap]] shows how any market can qualify. The project has published no live regional estimates.
