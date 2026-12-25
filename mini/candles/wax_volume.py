"""Wax needed for a cylindrical candle, with fragrance oil share.

Usage: python wax_volume.py [diameter_cm height_cm]
"""
import math
import sys

WAX_DENSITY_G_CM3 = 0.9  # soy wax, approx.


def wax_grams(diameter_cm: float, height_cm: float, wick_cm3: float = 1.0) -> float:
    """Grams of wax to fill a cylinder (minus wick volume)."""
    vol = math.pi * (diameter_cm / 2) ** 2 * height_cm - wick_cm3
    return max(vol, 0.0) * WAX_DENSITY_G_CM3


def fragrance_grams(wax_g: float, percent: float = 8.0) -> float:
    """Fragrance oil weight for a given load percentage."""
    return wax_g * percent / 100


if __name__ == "__main__":
    d, h = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (7.0, 8.0)
    w = wax_grams(d, h)
    print(f"{d}cm x {h}cm candle: {w:.0f} g wax + {fragrance_grams(w):.0f} g fragrance oil")
