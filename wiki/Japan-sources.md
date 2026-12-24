[[How it works]] · [[Data rules]] · [[Country integration]]

Japan tests four different collection methods. The sources below are candidates. **Verified** means a working collector has passed a manual source check, reconciliation where applicable, and a repeat run. All four are disabled pending review. A public page alone does not establish permission for automation or republication.

| Source | Format | Cadence | History or archive | Language | Units | Access limits | Verified? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Japan Customs](https://www.customs.go.jp/toukei/info/tsdl_e.htm) | CSV tables | Monthly | Year and edition listings | Japanese, English | t, thousand JPY | Review file terms. API requests need an application ID. | No |
| [ANRE stock report](https://www.enecho.meti.go.jp/category/electricity_and_gas/electricity_measures/pdf/denryoku_LNG_stock.pdf) | PDF | Weekly reference | Rolling URL. Full archive unconfirmed. | Japanese | 万トン | Check retention rights before snapshotting | No |
| [JERA](https://www.jera.co.jp/en/news/) | Web releases | When announced | Dated releases | Japanese, English | Varies, often MTPA | Review quotation and reuse rights | No |
| [JMA](https://www.data.jma.go.jp/risk/obsdl/) | Interactive export | Daily series | By station and date | Japanese | °C | Respect portal load and size limits | No |

## Trade cross-check

1. Select **Commodity by Country → Import** in [Customs downloads](https://www.customs.go.jp/toukei/info/tsdl_e.htm). For 2025 use the fixed January–December edition, table 25-05, chapters 25–27. Verify the LNG code 2711.11-000 for that year.
2. Read the December column. Exclude the annual total, pipeline gas, LPG and area totals. Confirm quantity position and scale against the original headers.
3. Compare the origin sum with [Values by Commodity → Import](https://www.e-stat.go.jp/en/stat-search/files?cycle=1&data=1&layout=datalist&metadata=1&page=1&tclass1=000001013183&tclass2=000001013185&tclass3val=0&toukei=00350300&tstat=000001013141). Match month, commodity, edition and valuation. Use the [Customs search](https://www.customs.go.jp/toukei/srch/index.htm) for an all-country quantity check if needed. These are separate tabulations from the same publisher.
4. Save the comparison locators and both differences. A missing matching control leaves that measure unverified.

## Inventory snapshots

The same ANRE file path has appeared with different reference dates. Treat it as replaceable. The URL alone cannot recover earlier editions. Keep the file fingerprint, capture time, printed publication and weekend dates and permitted copies. Do not claim a complete archive. Read the current total for covered power utilities, not the national stock or prior-year comparison. One 万トン equals 10,000 tonnes.

## Weather stations and company releases

The [JMA station table](https://www.data.jma.go.jp/risk/probability/info/number.html) identifies Tokyo (東京) as **47662** and Osaka (大阪) as **47772**. These are JMA station numbers. Verify the identifier scheme in the selected export before joining, since other station networks can use different numbers. Compare two daily means and quality flags by hand.

Use the [JERA agreement example](https://www.jera.co.jp/en/news/information/20260203_2351) to separate announcement date, expected delivery start and contracted rate. A Japanese buyer does not prove a cargo’s destination.

[Source playbook](https://github.com/shawnkhattak/asia-lng/blob/main/docs/03-sources.md) · [Candidate catalog](https://github.com/shawnkhattak/asia-lng/blob/main/catalog/japan.json)
