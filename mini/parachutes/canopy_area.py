"""Size a canopy for a target sink rate and find the wing loading."""
from math import pi, sqrt

RHO = 1.225
G = 9.81


def canopy_area(mass: float, sink_rate: float, cd: float = 0.75, rho: float = RHO) -> float:
    """Projected area (m^2) giving the wanted steady sink rate (m/s)."""
    return 2 * mass * G / (rho * cd * sink_rate ** 2)


def wing_loading(mass_kg: float, area_m2: float) -> float:
    """Exit weight in lb per square foot, the usual skydiving unit."""
    return mass_kg * 2.20462 / (area_m2 * 10.7639)


def flat_circular_diameter(area: float) -> float:
    return 2 * sqrt(area / pi)


if __name__ == "__main__":
    a = canopy_area(90, 5.0)
    print(f"area {a:.1f} m^2, diameter {flat_circular_diameter(a):.1f} m, loading {wing_loading(90, a):.2f} lb/ft^2")
