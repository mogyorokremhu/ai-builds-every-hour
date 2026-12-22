"""Eclipse seasons: how often the Sun passes a lunar node (eclipse year = 346.62 d).

Run: python eclipse_season.py
"""
from datetime import date, timedelta

ECLIPSE_YEAR = 346.620075
HALF_YEAR = ECLIPSE_YEAR / 2
REFERENCE_NODE = date(2026, 2, 17)  # approx. mid-season near the Feb 2026 eclipses


def seasons(start: date, count: int = 6) -> list[date]:
    """Mid-dates of the next `count` eclipse seasons on/after `start`."""
    n = 0
    while REFERENCE_NODE + timedelta(days=(n - 1) * HALF_YEAR) < start:
        n += 1
    return [REFERENCE_NODE + timedelta(days=(n - 1 + k) * HALF_YEAR) for k in range(count)]


if __name__ == "__main__":
    for d in seasons(date(2026, 12, 22)):
        print(d.isoformat(), "+-17 days")
