"""Spring/neap cycle: the M2 and S2 constituents drift in and out of phase."""

M2_SPEED = 28.9841042  # deg/hour
S2_SPEED = 30.0


def beat_period_days() -> float:
    """Days between successive spring tides (M2-S2 beat)."""
    return 360.0 / (S2_SPEED - M2_SPEED) / 24.0


def range_factor(day: float) -> float:
    """Relative tidal range (M2 + S2 amplitudes 1.0 + 0.4) on a given day."""
    import math
    phase = math.radians((S2_SPEED - M2_SPEED) * day * 24.0)
    a, b = 1.0, 0.4
    return math.sqrt(a * a + b * b + 2 * a * b * math.cos(phase))


def moon_phase_name(day: float) -> str:
    frac = (day % beat_period_days()) / beat_period_days()
    # the beat period is half a synodic month: spring at new and full moon
    names = ["spring (new/full moon)", "waning to neap", "neap (quarter moon)", "waxing to spring"]
    return names[int(frac * 4) % 4]


if __name__ == "__main__":
    print(f"Spring-to-spring interval: {beat_period_days():.2f} days")
    for d in range(0, 16):
        f = range_factor(d)
        print(f"day {d:2d}  range {f:4.2f}  {'=' * int(f * 20):<28} {moon_phase_name(d)}")
