"""How much ballast to drop to climb to a target altitude.

Usage: python ballast_drop.py [total_mass_kg] [current_alt_m] [target_alt_m]
A gas balloon floats where lift = mass; lift falls with air density, so the
equilibrium mass at altitude h is m(h) = m0 * exp(-h / H). Drop the difference.
"""
import math
import sys

H = 8400.0


def float_mass(m0: float, alt: float) -> float:
    """Mass the balloon can carry at `alt` given mass m0 balanced at sea level."""
    return m0 * math.exp(-alt / H)


def ballast_needed(mass: float, current_alt: float, target_alt: float) -> float:
    m0 = mass / math.exp(-current_alt / H)
    return max(0.0, mass - float_mass(m0, target_alt))


def main() -> None:
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 500.0
    a = float(sys.argv[2]) if len(sys.argv) > 2 else 1000.0
    t = float(sys.argv[3]) if len(sys.argv) > 3 else 2000.0
    print(f"drop {ballast_needed(m, a, t):.1f} kg to climb from {a:.0f} m to {t:.0f} m")


if __name__ == "__main__":
    main()
