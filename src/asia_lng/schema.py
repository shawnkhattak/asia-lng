"""Shared trade records and edition selection."""

import re
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


def aware(value: datetime) -> datetime:
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("expected a timestamp with UTC offset")
    return value


def edition_for(editions: list[dict], year: int, cutoff: datetime) -> dict:
    aware(cutoff)
    eligible = {}
    for edition in editions:
        if edition["year"] != year:
            continue
        stamp = aware(datetime.fromisoformat(edition["published_at"]))
        if stamp > cutoff:
            continue
        sequence = edition.get("sequence")
        if sequence is not None and (type(sequence) is not int or sequence < 0):
            raise ValueError("invalid revision sequence")
        revisions = eligible.setdefault(stamp, {})
        if sequence in revisions or (
            revisions and (None in revisions or sequence is None)
        ):
            raise ValueError("ambiguous release time, supply distinct sequences")
        revisions[sequence] = edition
    if not eligible:
        raise ValueError(f"No reviewed edition for {year} by this cutoff")
    latest = eligible[max(eligible)]
    return latest[max(latest)]


@dataclass(frozen=True)
class Trade:
    market: str
    month: str
    flow: str
    partner: str
    tonnes: Decimal | None
    value_local: Decimal | None
    currency: str
    source_id: str
    published_at: datetime
    flag: str

    def __post_init__(self):
        aware(self.published_at)
        if not re.fullmatch(r"[A-Z]{2}", self.market) or not re.fullmatch(
            r"[A-Z]{3}", self.currency
        ):
            raise ValueError("invalid market or currency")
        if not re.fullmatch(
            r"[0-9]{4}-(0[1-9]|1[0-2])", self.month
        ) or self.flow not in ("import", "export"):
            raise ValueError("invalid month or flow")
        if not self.partner.strip() or not self.source_id.strip():
            raise ValueError("missing partner or source")
        if self.flag not in ("reported", "estimated", "suppressed"):
            raise ValueError("missing or invalid flag")
        for value in (self.tonnes, self.value_local):
            if value is None and self.flag == "suppressed":
                continue
            if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
                raise ValueError("expected a finite non-negative Decimal")
