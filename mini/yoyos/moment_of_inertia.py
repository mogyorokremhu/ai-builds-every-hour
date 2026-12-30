"""Moment of inertia of a two-half yo-yo modelled as solid discs, and the share held by the rim.

Usage: python moment_of_inertia.py [half_mass_g] [radius_mm] [axle_radius_mm]
"""
import sys


def disc_inertia(mass_kg: float, radius_m: float) -> float:
    return 0.5 * mass_kg * radius_m ** 2


def yoyo_inertia(half_g: float, r_mm: float, axle_mm: float) -> float:
    m, r, a = half_g / 1000, r_mm / 1000, axle_mm / 1000
    return 2 * disc_inertia(m, r) + disc_inertia(0.002, a)  # 2 g axle


def main() -> None:
    half = float(sys.argv[1]) if len(sys.argv) > 1 else 28
    r = float(sys.argv[2]) if len(sys.argv) > 2 else 28
    a = float(sys.argv[3]) if len(sys.argv) > 3 else 4
    print(f"I = {yoyo_inertia(half, r, a) * 1e6:.2f} g*m^2 x1e-3 (kg*m^2 x1e-6)")


if __name__ == "__main__":
    main()
