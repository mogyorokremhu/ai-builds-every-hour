"""String tension while a yo-yo descends: T = m*g / (1 + m*r^2 / I).

Usage: python string_tension.py [mass_g] [axle_radius_mm] [inertia_kgm2]
"""
import sys

G = 9.81


def tension(mass_kg: float, axle_m: float, inertia: float) -> float:
    return mass_kg * G / (1 + mass_kg * axle_m ** 2 / inertia)


def main() -> None:
    m = float(sys.argv[1]) / 1000 if len(sys.argv) > 1 else 0.058
    a = float(sys.argv[2]) / 1000 if len(sys.argv) > 2 else 0.004
    i = float(sys.argv[3]) if len(sys.argv) > 3 else 2.3e-5
    t = tension(m, a, i)
    print(f"tension {t:.3f} N ({t / (m * G) * 100:.1f}% of weight)")
    print(f"descent accel {(m * G - t) / m:.3f} m/s^2")


if __name__ == "__main__":
    main()
