from .schema import Trade


def reconcile(rows: list[Trade], control: Trade) -> None:
    """Check a single month against an independently published national row."""
    if control.partner != "TOTAL" or not rows:
        raise ValueError("missing national total or origins")
    origins = set()
    for row in [control, *rows]:
        if row.flag != "reported":
            raise ValueError("cannot verify incomplete or estimated trade")
        if any(
            getattr(row, key) != getattr(control, key)
            for key in (
                "market",
                "month",
                "flow",
                "currency",
                "source_id",
                "published_at",
            )
        ):
            raise ValueError("mixed trade series or editions")
        if row.partner in origins:
            raise ValueError(f"duplicate partner {row.partner}")
        origins.add(row.partner)
    for field in ("tonnes", "value_local"):
        total = sum(getattr(row, field) for row in rows)
        expected = getattr(control, field)
        if total != expected:
            raise ValueError(
                f"{control.month} {field}: origins {total}, national {expected}"
            )
