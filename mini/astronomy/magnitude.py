"""Stellar magnitudes: brightness ratios, absolute magnitude, distance modulus."""
import math


def brightness_ratio(m1: float, m2: float) -> float:
    """How many times brighter a star of magnitude m1 is than one of m2."""
    return 10 ** (0.4 * (m2 - m1))


def distance_modulus(apparent: float, absolute: float) -> float:
    """Distance in parsecs from m - M = 5 log10(d) - 5."""
    return 10 ** ((apparent - absolute + 5) / 5)


def absolute_magnitude(apparent: float, parsecs: float) -> float:
    return apparent - 5 * math.log10(parsecs) + 5


def combine(m1: float, m2: float) -> float:
    """Combined magnitude of two close stars (e.g. a binary)."""
    return -2.5 * math.log10(10 ** (-0.4 * m1) + 10 ** (-0.4 * m2))


if __name__ == "__main__":
    assert abs(brightness_ratio(1, 6) - 100) < 1e-9
    assert abs(absolute_magnitude(4.83, 10) - (4.83 - 5 * 1 + 5)) < 1e-9
    assert abs(distance_modulus(4.83, 4.83) - 10) < 1e-9
    print(f"Sirius vs Polaris: {brightness_ratio(-1.46, 1.98):.1f}x brighter")
    print(f"Sun absolute magnitude from 1 AU: {absolute_magnitude(-26.74, 4.848e-6):.2f}")
    print(f"Two mag-2 stars combine to {combine(2, 2):.2f}")
    print(f"Star m=8.0, M=3.0 is {distance_modulus(8, 3):.0f} pc away")
