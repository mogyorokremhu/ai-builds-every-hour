"""Pressure height of a non-rigid airship: lifting gas expands, so lift is constant until the envelope is full."""
import math


def isa_density(h_m: float) -> float:
    """ISA air density (troposphere, kg/m^3)."""
    t = 288.15 - 0.0065 * h_m
    p = 101325.0 * (t / 288.15) ** 5.25588
    return p * 0.0289647 / (8.314462618 * t)


def pressure_height(fill_fraction: float) -> float:
    """Altitude at which a ballonet-less envelope filled to `fill_fraction` at sea level becomes full."""
    if not 0 < fill_fraction <= 1:
        raise ValueError("fill_fraction in (0,1]")
    lo, hi = 0.0, 11000.0
    target = 1.0 / fill_fraction  # volume ratio needed
    for _ in range(60):
        mid = (lo + hi) / 2
        if isa_density(0) / isa_density(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    for f in (0.95, 0.8, 0.6, 0.4):
        print(f"fill {f:.0%}: pressure height {pressure_height(f):7.0f} m")
