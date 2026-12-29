"""Euler buckling load of a tent pole: P = pi^2 * E * I / (K * L)^2 (pinned ends, K = 1)."""
import math

def tube_inertia(outer_mm: float, inner_mm: float) -> float:
    """Second moment of area in m^4 of a hollow tube."""
    return math.pi / 64 * ((outer_mm / 1000) ** 4 - (inner_mm / 1000) ** 4)

def buckling_load(e_pa: float, outer_mm: float, inner_mm: float, length_m: float, k: float = 1.0) -> float:
    return math.pi ** 2 * e_pa * tube_inertia(outer_mm, inner_mm) / (k * length_m) ** 2

if __name__ == "__main__":
    for name, e in (("aluminium", 69e9), ("fibreglass", 40e9)):
        print(f"{name} 9.5/8.0 mm, 1.2 m: {buckling_load(e, 9.5, 8.0, 1.2):.0f} N")
