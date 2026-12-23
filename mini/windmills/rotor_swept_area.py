"""Swept area and power density of a rotor."""
import math


def swept_area(diameter_m: float) -> float:
    """Circle swept by the blades, in m^2."""
    return math.pi * (diameter_m / 2) ** 2


def power_density(wind_ms: float, rho: float = 1.225) -> float:
    """Wind power per m^2 of swept area (W/m^2): 0.5 * rho * v^3."""
    return 0.5 * rho * wind_ms ** 3


def specific_power(rated_kw: float, diameter_m: float) -> float:
    """Rated power per swept area in W/m^2 (lower = better for light winds)."""
    return rated_kw * 1000 / swept_area(diameter_m)


if __name__ == "__main__":
    for d in (50, 90, 130):
        print(f"{d:>4} m rotor: {swept_area(d):8.0f} m^2, 3 MW -> {specific_power(3000, d):6.0f} W/m^2")
    for v in (4, 8, 12):
        print(f"{v:>2} m/s: {power_density(v):6.0f} W/m^2")
