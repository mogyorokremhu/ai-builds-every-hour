"""Tension swatch: scale a pattern's cast-on from your measured swatch gauge."""


def adjusted_cast_on(pattern_stitches: int, pattern_gauge: float, your_gauge: float) -> int:
    """Stitches to cast on so the finished width matches the pattern.

    Gauges are stitches per 10 cm. Result is rounded to the nearest whole stitch.
    """
    if min(pattern_stitches, pattern_gauge, your_gauge) <= 0:
        raise ValueError("all inputs must be positive")
    width_cm = pattern_stitches / pattern_gauge * 10
    return round(width_cm * your_gauge / 10)


if __name__ == "__main__":
    for g in (18, 22, 26):
        print(f"gauge {g}/10cm -> cast on {adjusted_cast_on(110, 22, g)}")
