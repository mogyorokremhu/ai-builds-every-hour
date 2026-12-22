"""Rough snow-bridge load check over a crevasse (educational, NOT for safety decisions).

Usage: python crevasse_bridge.py
"""
from __future__ import annotations

G = 9.81


def snow_load_kpa(thickness_m: float, density: float = 400.0) -> float:
    """Self-weight pressure of the snow layer in kPa."""
    return density * G * thickness_m / 1000.0


def person_load_kpa(mass_kg: float, contact_area_m2: float) -> float:
    """Pressure under a person (boots ~0.04 m2, skis ~0.3 m2, roped belay stance in between)."""
    return mass_kg * G / contact_area_m2 / 1000.0


def verdict(thickness_m: float, width_m: float, mass_kg: float, area_m2: float) -> str:
    """Crude heuristic: bridge capacity falls with span and rises with thickness squared."""
    capacity = 60.0 * thickness_m ** 2 / max(width_m, 0.1) ** 1.5 * 10  # kPa, tuned toy model
    demand = snow_load_kpa(thickness_m) + person_load_kpa(mass_kg, area_m2)
    ratio = capacity / demand
    label = "probably holds" if ratio > 2 else "marginal" if ratio > 1 else "do not cross"
    return f"capacity {capacity:.1f} kPa vs demand {demand:.1f} kPa -> {label} (ratio {ratio:.2f})"


if __name__ == "__main__":
    print("boots :", verdict(1.0, 0.8, 85, 0.04))
    print("skis  :", verdict(1.0, 0.8, 85, 0.30))
    print("thin  :", verdict(0.2, 3.0, 85, 0.04))
