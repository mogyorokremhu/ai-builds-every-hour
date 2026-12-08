"""Clock drift: convert ppm error to seconds gained/lost and time to resync."""


def drift_seconds(ppm: float, elapsed_s: float) -> float:
    """Seconds gained (+) or lost (-) after elapsed_s for a clock off by ppm."""
    return ppm * 1e-6 * elapsed_s


def per_day(ppm: float) -> float:
    return drift_seconds(ppm, 86400)


def days_until_off_by(ppm: float, limit_s: float) -> float:
    """Days until the accumulated error reaches limit_s seconds."""
    if ppm == 0:
        return float("inf")
    return limit_s / abs(per_day(ppm))


if __name__ == "__main__":
    for ppm in (1, 20, 100):  # TCXO, quartz watch, cheap crystal
        print(f"{ppm:>4} ppm: {per_day(ppm):+.3f} s/day, 1 s off in {days_until_off_by(ppm, 1):.1f} days")
