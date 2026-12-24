"""Validate local documentation, issue dependencies and the candidate catalog."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_docs():
    for folder in (ROOT, ROOT / "docs"):
        for doc in folder.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    require((doc.parent / link).is_file(), f"{doc}: {link}")
    seen = set()
    backlog = (ROOT / "docs/06-backlog.md").read_text(encoding="utf-8")
    for row in backlog.splitlines():
        if not re.match(r"^\| [A-F]\d\d ", row):
            continue
        key, _, deps, test = (field.strip() for field in row.strip("|").split("|"))
        require(key not in seen and test, row)
        require(deps == "None" or set(deps.split(", ")) <= seen, row)
        seen.add(key)
    require(len(seen) == 25, "Update expected backlog count after editing issues")
    return len(seen)


def check_catalog():
    sources = json.loads((ROOT / "catalog/japan.json").read_text(encoding="utf-8"))
    require(len({item["id"] for item in sources}) == len(sources) == 4, "Source IDs")
    for source in sources:
        url = urlsplit(source["url"])
        require(url.scheme == "https" and url.hostname in source["hosts"], source["id"])
        if source["enabled"]:
            require(source["access_review"] == "approved", source["id"])
    return len(sources)


if __name__ == "__main__":
    print(f"{check_docs()} issues in dependency order, {check_catalog()} source cards")
