"""Capacity factor of a turbine from a simple power curve and a wind-speed histogram."""

RATED_KW = 2000.0
CUT_IN, RATED_SPEED, CUT_OUT = 3.0, 12.0, 25.0


def power_kw(v: float) -> float:
    """Idealised power curve: cubic ramp from cut-in to rated, flat to cut-out, then shut down."""
    if v < CUT_IN or v >= CUT_OUT:
        return 0.0
    if v >= RATED_SPEED:
        return RATED_KW
    return RATED_KW * (v ** 3 - CUT_IN ** 3) / (RATED_SPEED ** 3 - CUT_IN ** 3)


def capacity_factor(hours_at_speed: dict[int, float]) -> float:
    """hours_at_speed maps integer m/s bins to hours per year."""
    total = sum(hours_at_speed.values())
    energy = sum(power_kw(v) * h for v, h in hours_at_speed.items())
    return energy / (RATED_KW * total)


if __name__ == "__main__":
    hist = {2: 900, 4: 1500, 6: 1900, 8: 1700, 10: 1200, 12: 800, 14: 450, 16: 200, 26: 110}
    print(f"hours binned: {sum(hist.values())}")
    print(f"capacity factor: {capacity_factor(hist):.1%}")
