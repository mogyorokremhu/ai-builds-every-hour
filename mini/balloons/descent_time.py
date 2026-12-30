"""Time to descend from an altitude at a constant rate, with a flare near the ground."""


def descent_time(alt_m: float, rate_ms: float, flare_m: float = 30.0, flare_rate: float = 1.0) -> float:
    """Seconds: cruise at rate_ms down to flare_m, then flare_rate for the last stretch."""
    if alt_m <= flare_m:
        return alt_m / flare_rate
    return (alt_m - flare_m) / rate_ms + flare_m / flare_rate


if __name__ == "__main__":
    for h in (100, 500, 1000, 2000):
        t = descent_time(h, 3.0)
        print(f"{h:5d} m at 3 m/s -> {t/60:5.1f} min")
