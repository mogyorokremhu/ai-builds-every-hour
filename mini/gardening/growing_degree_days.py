"""Growing degree days from daily min/max temperatures."""


def gdd(tmin: float, tmax: float, base: float = 10.0, cap: float = 30.0) -> float:
    """Daily GDD using the averaging method with base/cap clamping."""
    lo = min(max(tmin, base), cap)
    hi = min(max(tmax, base), cap)
    return (lo + hi) / 2 - base


def days_to_maturity(daily: list[tuple[float, float]], needed: float, base: float = 10.0):
    """First day index (1-based) when accumulated GDD reaches `needed`, else None."""
    total = 0.0
    for day, (tmin, tmax) in enumerate(daily, 1):
        total += gdd(tmin, tmax, base)
        if total >= needed:
            return day
    return None


if __name__ == "__main__":
    week = [(8, 18), (10, 22), (12, 26), (14, 31), (11, 20), (9, 17), (13, 27)]
    print("daily GDD:", [round(gdd(a, b), 1) for a, b in week])
    print("sweet corn (~120 GDD) ready on day", days_to_maturity(week * 10, 120))
