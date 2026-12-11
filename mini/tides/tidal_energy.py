"""Tidal barrage energy: E = 0.5 * rho * g * A * h^2 per fill, and mean power over a tide.

Run: python tidal_energy.py [area_km2] [range_m]
"""
import sys

RHO, G = 1025.0, 9.81
M2_PERIOD_S = 12.42 * 3600


def energy_per_tide(area_km2: float, range_m: float, efficiency: float = 0.3) -> float:
    """Joules harvested per tidal cycle (one fill + empty), generating on ebb only."""
    return 0.5 * RHO * G * area_km2 * 1e6 * range_m ** 2 * efficiency


def mean_power_mw(area_km2: float, range_m: float, efficiency: float = 0.3) -> float:
    """Average electrical power in MW over a M2 cycle."""
    return energy_per_tide(area_km2, range_m, efficiency) / M2_PERIOD_S / 1e6


def homes_powered(power_mw: float, kw_per_home: float = 0.5) -> int:
    return int(power_mw * 1000 / kw_per_home)


if __name__ == "__main__":
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
    r = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    p = mean_power_mw(a, r)
    print(f"basin {a} km2, range {r} m: {p:.0f} MW mean (~{homes_powered(p):,} homes)")
