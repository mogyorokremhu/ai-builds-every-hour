"""Cruise power and range of a streamlined hull from a simple drag model."""
import math


def drag_force(speed: float, volume: float, cd_vol: float = 0.025, rho: float = 1.225) -> float:
    """Drag using volumetric coefficient: D = 0.5 rho v^2 Cd V^(2/3)."""
    return 0.5 * rho * speed**2 * cd_vol * volume ** (2 / 3)


def cruise_power_kw(speed: float, volume: float, efficiency: float = 0.6) -> float:
    return drag_force(speed, volume) * speed / efficiency / 1000


def range_km(speed: float, volume: float, fuel_kg: float, sfc_kg_per_kwh: float = 0.25) -> float:
    p = cruise_power_kw(speed, volume)
    hours = fuel_kg / (p * sfc_kg_per_kwh)
    return hours * speed * 3.6


if __name__ == "__main__":
    v = 200_000
    for kn in (40, 60, 80):
        ms = kn * 0.5144
        print(f"{kn} kn: {cruise_power_kw(ms, v):8.0f} kW, range {range_km(ms, v, 60000):8.0f} km")
