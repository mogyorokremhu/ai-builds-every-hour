"""Perfume concentration classes and how much oil a blend needs."""

CLASSES = [("eau fraiche", 1, 3), ("eau de cologne", 2, 5), ("eau de toilette", 5, 15),
           ("eau de parfum", 15, 20), ("parfum", 20, 30)]  # % aromatic oil range


def classify(percent_oil: float) -> str:
    """Name the class whose range contains `percent_oil` (last matching, else closest)."""
    best = min(CLASSES, key=lambda c: 0 if c[1] <= percent_oil <= c[2] else min(abs(percent_oil - c[1]), abs(percent_oil - c[2])))
    return best[0]


def oil_needed(total_ml: float, percent_oil: float) -> float:
    """Millilitres of fragrance oil for a blend of `total_ml` at `percent_oil`."""
    return round(total_ml * percent_oil / 100, 2)


if __name__ == "__main__":
    for pct in (2, 8, 18, 25):
        print(f"{pct:>2}% -> {classify(pct):16} {oil_needed(50, pct)} ml oil in 50 ml")
