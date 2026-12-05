"""Classify rainfall rate (mm/h) and compute accumulation."""


def classify(rate_mm_h: float) -> str:
    """Return a descriptive category for a rain rate in mm/h."""
    if rate_mm_h <= 0:
        return "none"
    for limit, name in ((2.5, "light"), (7.6, "moderate"), (50, "heavy")):
        if rate_mm_h < limit:
            return name
    return "violent"


def accumulation(rates_mm_h, minutes_each: float) -> float:
    """Total rainfall in mm from equally spaced rate samples."""
    return sum(r * minutes_each / 60.0 for r in rates_mm_h)


if __name__ == "__main__":
    assert classify(0) == "none"
    assert classify(1) == "light"
    assert classify(5) == "moderate"
    assert classify(20) == "heavy"
    assert classify(80) == "violent"
    assert abs(accumulation([6, 6, 6, 6], 15) - 6.0) < 1e-9
    print("rates:", {r: classify(r) for r in (0.5, 4, 12, 60)})
    print("accumulated mm:", accumulation([1, 3, 8, 2], 30))
