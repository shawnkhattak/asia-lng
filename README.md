# Asia LNG

[Wiki](https://github.com/shawnkhattak/asia-lng/wiki) · [Milestones](https://github.com/shawnkhattak/asia-lng/milestones) · [Issues](https://github.com/shawnkhattak/asia-lng/issues) · [Source catalog](catalog/japan.json)

**How much LNG did Japan import each month, where did it come from, and what was the average declared value per tonne?**

Asia LNG aims to answer that question from public data and trace each figure to its original release. The Japan pilot will connect trade statistics, power-sector stocks, weather and contract announcements. The first release targets a year of reconciled imports by country of origin.

**Current status** · The offline CLI reads four candidate source records and demonstrates how a correction changes a monthly total. All example figures are synthetic. Live collectors, PostgreSQL and agent workflows are planned.

## Try the example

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

## Japan pilot

| Source | Measure | Main check |
| --- | --- | --- |
| Japan Customs via e-Stat | Monthly imports and declared CIF value | Reconcile origin rows to the national total |
| ANRE | Weekend LNG stock for major power utilities | Verify the scope, reference date and unit |
| JERA | Contract announcements | Link reports of the same agreement |
| JMA | Daily station temperature | Preserve station and quality flags |

## Roadmap

| Milestone | Completion test |
| --- | --- |
| [A · Source evidence](https://github.com/shawnkhattak/asia-lng/milestone/1) | Confirm the customs file layout and control totals |
| [B · First month](https://github.com/shawnkhattak/asia-lng/milestone/2) | Reproduce December 2025 by origin |
| [C · Trade history · v0.1.0](https://github.com/shawnkhattak/asia-lng/milestone/3) | Reconcile twelve months and preserve corrections |
| [D · Stocks and news](https://github.com/shawnkhattak/asia-lng/milestone/4) | Review inventory reports and multilingual contract claims |
| [E · Browser and discovery](https://github.com/shawnkhattak/asia-lng/milestone/5) | Replay an approved browser recipe and detect a layout change |
| [F · Japan pilot · v0.2.0](https://github.com/shawnkhattak/asia-lng/milestone/6) | Verify analyst views, scheduled checks and recovery |

## Development

Start with [Python tooling](https://github.com/shawnkhattak/asia-lng/issues/1) or [customs verification](https://github.com/shawnkhattak/asia-lng/issues/2). Keep original downloads, credentials and private evidence outside Git. Use synthetic fixtures for tests. Verify each publisher's access, reuse and retention conditions before activating an adapter.

[Release criteria](docs/01-product.md) · [Architecture and agents](docs/02-architecture.md) · [Source playbook](docs/03-sources.md) · [Data model](docs/04-data-model.md) · [Operations](docs/05-operations.md) · [Backlog](docs/06-backlog.md)
