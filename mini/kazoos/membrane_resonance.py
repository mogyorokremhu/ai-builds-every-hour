"""Kazoo membrane buzz: fundamental frequency of a circular membrane under tension.

f01 = (2.405 / (2*pi*a)) * sqrt(T / sigma), with T tension (N/m), sigma areal density (kg/m^2).
"""
import math


def membrane_f01(radius_m: float, tension_n_per_m: float, areal_density: float) -> float:
    return 2.405 / (2 * math.pi * radius_m) * math.sqrt(tension_n_per_m / areal_density)


if __name__ == "__main__":
    for t in (20, 50, 100):
        print(f"tension {t:>3} N/m -> {membrane_f01(0.008, t, 0.02):7.1f} Hz")
