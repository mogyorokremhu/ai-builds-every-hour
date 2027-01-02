"""Frequency of a harp string from length, tension and linear density (Mersenne's law)."""
from math import sqrt


def frequency_hz(length_m: float, tension_n: float, linear_density_kg_m: float) -> float:
    """f = (1 / 2L) * sqrt(T / mu)."""
    return sqrt(tension_n / linear_density_kg_m) / (2.0 * length_m)


if __name__ == "__main__":
    for length in (0.3, 0.6, 1.2):
        print(f"{length} m string ->", round(frequency_hz(length, 60.0, 0.0008), 1), "Hz")
