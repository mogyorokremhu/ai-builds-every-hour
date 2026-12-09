"""Crust thickness on a cooling lava flow: thickness grows with sqrt(time) (Stefan-like)."""
import math

KAPPA = 7e-7  # thermal diffusivity of basalt, m^2/s


def crust_thickness(seconds: float, k: float = 1.0) -> float:
    """Approximate solid crust thickness in metres after `seconds`; k is a fudge factor."""
    return k * 2 * math.sqrt(KAPPA * seconds)


def time_to_thickness(metres: float, k: float = 1.0) -> float:
    """Seconds needed for the crust to reach `metres` thick."""
    return (metres / (2 * k)) ** 2 / KAPPA


if __name__ == "__main__":
    for label, s in [("1 minute", 60), ("1 hour", 3600), ("1 day", 86400), ("1 year", 3.15e7)]:
        print(f"{label:9s} crust ~ {crust_thickness(s):7.3f} m")
    print(f"1 m crust takes ~ {time_to_thickness(1.0) / 86400:.1f} days")
    assert abs(crust_thickness(4 * 3600) / crust_thickness(3600) - 2) < 1e-9
