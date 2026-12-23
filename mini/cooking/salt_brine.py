"""Brine recipe: grams of salt needed for a target percentage salinity."""


def salt_grams(water_ml: float, percent: float) -> float:
    """Salt (g) for a brine of `percent` w/v, assuming 1 ml water = 1 g."""
    return round(water_ml * percent / 100, 1)


if __name__ == "__main__":
    for pct in (2, 5, 8):
        print(f"{pct}% brine, 1 L: {salt_grams(1000, pct)} g salt")
