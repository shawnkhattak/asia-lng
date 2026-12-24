# 3 · Japan source playbook

[The registry](../catalog/japan.json) proposes four collection jobs. Each starts disabled. These are public entry points, not validated production adapters. For each source record owner, terms URL, access review date, allowed retrieval, retention, model processing, redistribution, cadence, rate limits, authentication, attribution and fallback. Keep uncertain permissions pending. Check the publisher's release calendar. A cadence is a planning assumption until observed.

## 1 · Japan Customs via e-Stat · monthly trade

**Question.** How many tonnes came from each country of origin and what was their declared CIF value?

1. Start at [Japan Customs downloads](https://www.customs.go.jp/toukei/info/tsdl_e.htm). Choose Data for Japan → Commodity by Country → Import. The [e-Stat monthly index](https://www.e-stat.go.jp/en/stat-search/files?cycle=1&cycle_facet=cycle&data=1&layout=datalist&metadata=1&page=1&tclass1=000001013180&tclass2=000001013182&tclass3val=0&toukei=00350300&tstat=000001013141) lists year and survey month.
2. For a reproducible first sample use [2025 December, table 25-05, Section V, chapters 25–27](https://www.e-stat.go.jp/en/stat-search/files?cycle=1&cycle_facet=cycle&data=1&layout=datalist&metadata=1&month=24101212&page=1&result_back=1&tclass1=000001013180&tclass2=000001013182&tclass3val=0&toukei=00350300&tstat=000001013141&year=20250). Its listing describes the fixed January–December edition. Check metadata at runtime. Resolve files by section, commodity coverage, edition and year. IDs can change.
3. Save an allowed original privately. Capture release label and update date separately. Inspect actual headers, character encoding, quotes, missing markers, quantity positions, country codes and monthly versus cumulative fields. Document a redacted mapping before writing the parser. The listing alone cannot establish these details.
4. Keep codes as strings. Normalize punctuation only according to the publisher's format. Verify 2711.11-000 against the applicable year's nomenclature. The [2026 classification](https://www.customs.go.jp/tariff/2026_04_01/naccscode202604_3.html) gives MT for LNG. Exclude gaseous natural gas 2711.21 and LPG. Do not assume a code is unchanged across backfills.
5. Read [Customs methodology](https://www.customs.go.jp/toukei/sankou/howto/gaiyou_e.htm). Import partner is origin, valuation is CIF and published values use thousands of yen rounded down. Confirm the selected export matches. Preserve the literal value, multiply once by 1,000 and retain rounding metadata. Report nominal JPY per tonne. This measure includes different contractual arrangements and cannot substitute for a spot assessment.
6. Unpivot monthly columns if present. Reject cumulative totals in the monthly field. If only cumulative data exists, hold it until a same-vintage differencing rule is tested. Never treat future blank months as zero. Keep national totals and regional aggregates outside the origin detail.
7. Reproduce December independently via the [official query interface](https://www.customs.go.jp/toukei/srch/index.htm) or another published national table. Match period, unit, coverage and revision status. Record both totals, exact differences and source links. Start with exact matching. Allow a documented rounding tolerance only after confirming both tables' aggregation rules. Unexplained differences block publication.
8. Retrieve each distinct annual file once per edition. Parse all requested months from that artifact. Recheck recent months on each release and older years when the publisher issues fixes. A replacement covering only part of a year must not erase other months.

**First research output.** Produce a one-page source note with official totals, two hand-checked origin rows, unresolved codes, the time of retrieval and whether publication time is known. A year-end fixed file does not reconstruct the original preliminary data.

## 2 · ANRE · weekly power-sector inventory

[Japanese inventory PDF](https://www.enecho.meti.go.jp/category/electricity_and_gas/electricity_measures/pdf/denryoku_LNG_stock.pdf) · Search phrase 発電用ＬＮＧの在庫状況.

- Treat the URL as mutable. Save each permitted distinct version by digest, including release date, actual weekend reference date and page number. A repeated URL does not imply the same document.
- Extract text and table coordinates first. Use OCR only on pages that need it. Normalize full-width digits, Japanese era dates and whitespace while retaining original spans. Treat 万トン as 10,000 metric tonnes per displayed unit when that label applies.
- Verify that the value is the current weekend total for major power utilities. Avoid mixing in the previous year's month-end, historical averages or chart labels. Record coverage changes as distinct series. Never label this national LNG storage.
- If the PDF lacks a year, contains multiple possible current values or changes layout, require review. Test two distinct reports. If a historic archive is unavailable, start snapshots now and label earlier dates uncovered.

## 3 · JERA · corporate announcements and wider news

Start with [JERA news](https://www.jera.co.jp/en/news/) and the [QatarEnergy agreement](https://www.jera.co.jp/en/news/information/20260203_2351). The example announces a 27-year agreement for 3.0 million tonnes per year with deliveries expected from 2028. Preserve year precision. A Japanese buyer does not establish a cargo destination.

- Check permitted feeds or index links first. Collect canonical URL, language, headline, published time, modified time and permitted evidence. Store full text only when allowed. Group language variants. Keep retractions and corrections linked to the original.
- Start with contracts. Extract agreement stage, parties and roles, quantity bounds, unit, delivery terms, date precision and conditions. Distinguish proposals, signed contracts, amendments and deliveries. Represent unknown quantities as null. Do not invent an end date or compute realized supply.
- Add issuer releases, regulator notices and reviewed local news feeds via the same adapter interface. Secondary reports create claims, not automatic confirmation. Prefer primary sources for verification. A syndicated article and its copies are one reporting chain.
- Next event types, in order, are tenders, maintenance, unplanned outages and policy. Each needs its own fields and labeled examples before activation. For an outage keep capacity affected, expected return, actual return and incoming updates distinct.

## 4 · JMA · browser exercise and demand context

[Historical data download](https://www.data.jma.go.jp/risk/obsdl/) · [Official guide](https://www.data.jma.go.jp/risk/obsdl/top/help2.html).

Use Tokyo and Osaka initially. Select station, daily mean temperature, a seven-day range and quality indicators. Save the export and manually compare two dates. Repeat on another month in a clean session. Prefer a simpler permitted file route if found. Where automation is unavailable, support file import and test the recipe against a synthetic interaction page.

Use station identifiers and Japan local days. Preserve station relocation and quality flags. Exclude questionable observations from derived figures by default and show coverage. For an illustrative base of 18°C compute daily HDD as max(0, 18 − mean) and CDD as max(0, mean − 18). Label the base and station. Require complete coverage for monthly totals. Do not infer national temperature from these two stations.

## Candidate discovery template

Search in local language and English. Record the original term, translated measure, publisher, evidence excerpt or locator, country, geographic level, reporting lag, original unit, revision policy, earliest verified period, latest period, access requirements, collection route, expected maintenance and a sample comparison. Reject duplicate mirrors and incomplete scope matches. A search result is a lead until the source is opened and its meaning checked.
