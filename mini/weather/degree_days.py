"""Heating and cooling degree days from daily min/max temperatures."""


def degree_days(tmin: float, tmax: float, base: float = 18.0):
    """Return (heating, cooling) degree days using the daily mean method."""
    mean = (tmin + tmax) / 2.0
    return max(base - mean, 0.0), max(mean - base, 0.0)


def totals(days, base: float = 18.0):
    """Sum degree days over an iterable of (tmin, tmax) pairs."""
    h = c = 0.0
    for lo, hi in days:
        dh, dc = degree_days(lo, hi, base)
        h += dh
        c += dc
    return h, c


if __name__ == "__main__":
    assert degree_days(0, 10) == (13.0, 0.0)
    assert degree_days(20, 30) == (0.0, 7.0)
    assert degree_days(14, 22) == (0.0, 0.0)
    assert totals([(0, 10), (20, 30)]) == (13.0, 7.0)
    print("week:", totals([(2, 9), (4, 11), (8, 15), (12, 21), (15, 27), (10, 18), (5, 12)]))
