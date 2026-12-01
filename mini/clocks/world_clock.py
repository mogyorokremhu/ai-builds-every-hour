"""World clock table using fixed UTC offsets (no tz database needed)."""
from datetime import datetime, timedelta, timezone

CITIES = [
    ("Los Angeles", -8), ("New York", -5), ("Sao Paulo", -3), ("London", 0),
    ("Budapest", 1), ("Cairo", 2), ("Moscow", 3), ("Mumbai", 5.5),
    ("Singapore", 8), ("Tokyo", 9), ("Sydney", 11), ("Auckland", 13),
]


def table(now: datetime | None = None) -> list[str]:
    now = now or datetime.now(timezone.utc)
    rows = []
    for name, off in CITIES:
        t = now + timedelta(hours=off)
        mark = "day " if 6 <= t.hour < 20 else "night"
        rows.append(f"{name:<12} UTC{off:+05.1f}  {t:%a %H:%M}  {mark}")
    return rows


if __name__ == "__main__":
    print("\n".join(table()))
