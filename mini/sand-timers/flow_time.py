"""Estimate how long an hourglass takes to empty (Beverloo-style granular flow)."""
import math


def flow_rate(orifice_d_m: float, density: float = 1600.0, grain_d_m: float = 0.0005, g: float = 9.81) -> float:
    """Mass flow rate in kg/s: W = C * rho * sqrt(g) * (D - k*d)^2.5 (C=0.58, k=1.5)."""
    eff = max(orifice_d_m - 1.5 * grain_d_m, 0.0)
    return 0.58 * density * math.sqrt(g) * eff ** 2.5


def empty_time(mass_kg: float, orifice_d_m: float) -> float:
    """Seconds to empty `mass_kg` of sand (rate is independent of fill height)."""
    w = flow_rate(orifice_d_m)
    return math.inf if w == 0 else mass_kg / w


if __name__ == "__main__":
    for m, d in [(0.05, 0.003), (0.1, 0.004), (0.2, 0.005)]:
        print(f"{m*1000:.0f} g through {d*1000:.0f} mm: {empty_time(m, d)/60:.1f} min")
