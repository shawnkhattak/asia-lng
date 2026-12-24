[[Regional roadmap]] · [[System architecture]] · [[Collector workflow]]

## Add one measure at a time

A market can have reliable import data but no comparable inventory series. Review sources separately for each measure. A country can be a reporter, a supplier or both. Keep trade directions distinct.

1. Start with the [intake template](https://github.com/shawnkhattak/asia-lng/blob/main/research/market-template.json). Document local language, access, release calendar, units and comparison totals.
2. Keep local formats and conversion rules in a reader. Put only reviewed source metadata in the runtime catalog. A listing is not permission to fetch.
3. Compare one month by hand, then a year. Verify the Japan example still works. Do not require a specific second country.
4. Record an inclusion decision for each comparison and publish its limitations.

## Proposed adapter contract

The following Python interface illustrates the intended boundary. It is a design example. The [working offline module](https://github.com/shawnkhattak/asia-lng/blob/main/src/asia_lng/markets.py) currently provides catalog reading and trade totals only.

```python
from datetime import date
from pathlib import Path
from typing import Iterable, Protocol

class Adapter(Protocol):
    def discover(self, start: date, end: date) -> list[dict]: ...
    def acquire(self, release: dict, destination: Path) -> Path: ...
    def parse(self, artifact: Path) -> Iterable[dict]: ...
    def normalize(self, row: dict, mappings: dict) -> dict: ...
```

Place a reader at `src/asia_lng/countries/<market>/<source>.py`. Each parsed row retains a literal value, unit and source locator. Return one [[Data dictionary]] observation per measure. Shared code handles checks and publication.

| Proposed test path under tests/fixtures/&lt;market&gt;/&lt;source&gt;/ | Purpose |
| --- | --- |
| normal.csv and expected.json | Hand-verified partner totals |
| withheld.csv | Suppressed value stays unknown |
| changed-unit.csv | New multiplier requires review |
| revision.csv | Removed partner disappears only after approval |

## Copy this comparison worksheet

| Measure | Reporter A and definition | Reporter B and definition | Period and unit | Conversion or evidence | Decision and reviewer |
| --- | --- | --- | --- | --- | --- |
| Trade by partner | | | | | |
| Inventory coverage | | | | | |
| Contract stage | | | | | |
| Weather station scope | | | | | |

Use **comparable**, **transformed** or **excluded**. Leave unreviewed pairs out of calculations. For example, equal tonnes cannot make origin and consignment interchangeable.

[Integration specification](https://github.com/shawnkhattak/asia-lng/blob/main/docs/07-integration.md)
