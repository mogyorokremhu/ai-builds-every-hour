"""Pendulum clock rate: how many seconds per day a clock gains or loses with temperature or amplitude."""
import math

G = 9.81
DAY = 86400


def seconds_per_day_from_length(rel_change: float) -> float:
    """A fractional length change dL/L alters the period by half that; positive means it runs slow."""
    return -DAY * rel_change / 2


def thermal_error(alpha: float, delta_t: float) -> float:
    """Daily drift (s) of a rod with expansion coefficient ``alpha`` (1/K) when warmed by ``delta_t`` K."""
    return seconds_per_day_from_length(alpha * delta_t)


def amplitude_error(theta0_deg: float) -> float:
    """Daily loss (s) caused by finite amplitude: T grows by about theta0^2 / 16."""
    th = math.radians(theta0_deg)
    return -DAY * (th ** 2 / 16)


if __name__ == "__main__":
    print(f"steel rod +10 K: {thermal_error(12e-6, 10):+.2f} s/day")
    print(f"invar rod +10 K: {thermal_error(1.2e-6, 10):+.2f} s/day")
    for a in (2, 4, 6):
        print(f"amplitude {a} deg: {amplitude_error(a):+.2f} s/day")
