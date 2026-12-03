"""Planting dates relative to the last spring frost (standard library only)."""
from datetime import date, timedelta

# crop: (weeks relative to last frost; negative = before, kind)
CROPS = {
    "peas": (-6, "direct sow"),
    "spinach": (-5, "direct sow"),
    "lettuce": (-4, "direct sow"),
    "carrots": (-3, "direct sow"),
    "tomatoes": (-6, "start indoors"),
    "peppers": (-8, "start indoors"),
    "beans": (1, "direct sow"),
    "cucumbers": (2, "direct sow"),
    "squash": (2, "direct sow"),
}


def plan(last_frost: date) -> list[tuple[date, str, str]]:
    """Return (date, crop, action) rows sorted by date."""
    rows = [(last_frost + timedelta(weeks=w), c, a) for c, (w, a) in CROPS.items()]
    return sorted(rows)


def main() -> None:
    frost = date(2027, 4, 25)
    print(f"Last frost: {frost}")
    for d, crop, action in plan(frost):
        print(f"{d}  {crop:<10} {action}")


if __name__ == "__main__":
    main()
