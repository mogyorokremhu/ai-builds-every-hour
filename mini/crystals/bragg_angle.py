"""Bragg angle: n*lambda = 2*d*sin(theta). Usage: python bragg_angle.py [wavelength_A] [d_A] [order]"""
import math
import sys


def bragg_angle(wavelength: float, d: float, order: int = 1) -> float | None:
    """Return the diffraction angle in degrees, or None if no reflection exists."""
    s = order * wavelength / (2 * d)
    return math.degrees(math.asin(s)) if 0 < s <= 1 else None


if __name__ == "__main__":
    lam = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5406  # Cu K-alpha
    d = float(sys.argv[2]) if len(sys.argv) > 2 else 3.136  # NaCl (200)-ish
    for n in range(1, 5):
        a = bragg_angle(lam, d, n)
        print(f"order {n}: " + (f"theta = {a:.2f} deg" if a else "no reflection"))
