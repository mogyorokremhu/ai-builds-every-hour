"""Planting calendar: sowing and transplant dates counted back from the last frost.

Usage: python planting_calendar.py [last_frost YYYY-MM-DD]
"""
import sys
from datetime import date, timedelta

# crop: (weeks before last frost to start indoors, weeks after frost to transplant out)
CROPS = {
    "tomato": (6, 1),
    "pepper": (8, 2),
    "lettuce": (4, -2),
    "basil": (5, 1),
    "broccoli": (6, -2),
}


def schedule(last_frost: date) -> list[tuple[str, date, date]]:
    """(crop, sow indoors, transplant) sorted by sowing date."""
    rows = []
    for crop, (before, after) in CROPS.items():
        sow = last_frost - timedelta(weeks=before)
        out = last_frost + timedelta(weeks=after)
        rows.append((crop, sow, out))
    return sorted(rows, key=lambda r: r[1])


def main(argv: list[str]) -> None:
    frost = date.fromisoformat(argv[0]) if argv else date(2027, 4, 20)
    print(f"last frost: {frost}")
    for crop, sow, out in schedule(frost):
        print(f"{crop:<9} sow {sow}  transplant {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
