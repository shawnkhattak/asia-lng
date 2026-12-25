# Asia LNG

How much liquefied natural gas (LNG) does each Asian market import, where does it come from, and what does it cost?

I started this project because answering those questions often means digging through government tables in different languages and formats. The goal is to make public trade data easier to compare across Asia, one market at a time.

**Japan is the first working example.** [Explore the 2025 data](exports/jp_2025.csv). All 12 months match Japan’s published national totals for both weight and value.

## How it works

1. A country adapter saves the original files and translates local headings and units into a common format.
2. A shared check adds up imports by origin and compares them with the national total.
3. If both numbers match for every requested month, the CLI writes one CSV with one row per month and origin.

## Run Japan

From this checkout, use Python 3.11+ and curl.

```sh
python -m pip install .
asia-lng run jp --month 2025-12
asia-lng run jp --year 2025
```

The first run downloads two e-Stat files. Later runs reuse them. Open `data/jp_2025.csv` for the full year. December alone totals **6,538,367 tonnes** worth **¥561,150,364,000**.

[Data fields and checks](docs/schema.md) · [Sources, coverage and future work](docs/sources.md)
