"""Validate local documentation, issue dependencies and the candidate catalog."""
import re
from pathlib import Path
from urllib.parse import urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]


sys.path.insert(0, str(ROOT / "src"))
from asia_lng.markets import sources  # noqa: E402


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_docs():
    for folder in (ROOT, ROOT / "docs", ROOT / "research", ROOT / "wiki"):
        for doc in folder.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    require((doc.parent / link).is_file(), f"{doc}: {link}")
    for page in (ROOT / "wiki").glob("*.md"):
        for name in re.findall(r"\[\[([^\]]+)\]\]", page.read_text(encoding="utf-8")):
            target = page.with_name(name.replace(" ", "-") + ".md")
            require(target.is_file(), f"{page}: {name}")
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
    cards = list(sources(ROOT / "catalog"))
    require(cards, "Empty catalog")
    for source in cards:
        url = urlsplit(source["url"])
        require(url.scheme == "https" and url.hostname in source["hosts"], source["id"])
        if source["enabled"]:
            require(source["access_review"] == "approved", source["id"])
    return len(cards)


if __name__ == "__main__":
    print(f"{check_docs()} Japan pilot issues in dependency order, {check_catalog()} source cards")
