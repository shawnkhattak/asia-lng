# Japan Customs monthly LNG imports

Source attribution for the [export](../exports/jp_2025.csv) and [test excerpts](../tests/fixtures). Derived from the Ministry of Finance, Trade Statistics of Japan, via [e-Stat](https://www.e-stat.go.jp/en/). These are independently processed files. [Terms of use](https://www.e-stat.go.jp/en/node/308).

## Coverage and access

The [catalog](../catalog/japan.json) pins one fixed edition for January through December 2025. It contains two public, direct CSV downloads. Both carry monthly columns alongside annual totals.

| File | Use | Original CSV |
| --- | --- | --- |
| Commodity by Country, imports, section V, chapters 25–27 | Weight and value by origin | [000040524644](https://www.e-stat.go.jp/en/stat-search/file-download?statInfId=000040524644&fileKind=1) |
| Values by Commodity, imports | National control for the same commodity | [000040524663](https://www.e-stat.go.jp/en/stat-search/file-download?statInfId=000040524663&fileKind=1) |

Both listings give 12 November 2026 as the update date, without a time. The catalog uses midnight at the start of 13 November in Japan as a conservative availability bound. It does not reconstruct what was known in 2025. No earlier editions are enabled.

Access review covers these public downloads only. The adapter requires explicit approval, an enabled source and an allowlisted HTTPS download URL. No login, redirects, discovery or scheduled requests. A changed checksum stops ingestion. Review the new file pair, access conditions and availability date before adding another edition. Keep prior versions.

Each original is stored unchanged in `data/raw/<sha256>/` with a receipt recording URL, checksum and UTC retrieval time. Back up the two folders together. The hashes in every output row identify the exact files used.

## Reading the tables

Filter import code 2 and Japan commodity code 271111000. Country is the Japan Customs origin code. For each month use Quantity2 in metric tonnes and multiply Value by 1,000 to convert thousands of yen to yen. Import value includes cost, insurance and freight. See [Japan Customs definitions](https://www.customs.go.jp/toukei/sankou/howto/gaiyou_e.htm).

Numeric cells, including explicit zeros, are reported. Unknown symbols and blanks stop the run. The fixtures retain the header, LNG rows and one unrelated commodity per file to test filtering. The export reshapes the 17 origins into 204 monthly records. The year totals 64,977,043 tonnes and ¥5,700,365,674,000.

## Later

Milestones G–L are frozen. Revisit a second market only after Japan has a reproducible year of archived inputs, twelve reconciled months and one verified export. Use the [same adapter contract](schema.md) for each new market and check local definitions before joining data.

Deferred work includes utility stocks (`jp_anre_stock`), company news (`jp_jera_news`) and weather (`jp_jma_daily`). Consider agents only for unstructured documents where a deterministic parser falls short.
