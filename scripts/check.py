"""Offline catalog and documentation checks."""

import re
from datetime import datetime
from pathlib import Path

from asia_lng.adapters.jp_customs import catalog, validate
from asia_lng.schema import aware

root = Path(__file__).resolve().parents[1]
source = catalog()
assert source["id"] == "jp_customs_import" and source["market"] == "JP"
assert source["editions"]
for edition in source["editions"]:
    validate(source, edition)
    aware(datetime.fromisoformat(edition["published_at"]))
    assert edition["detail"]["sha256"] != edition["control"]["sha256"]
for doc in [root / "README.md", *(root / "docs").glob("*.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
        if not link.startswith(("https://", "#")):
            assert (doc.parent / link.split("#")[0]).exists(), link
