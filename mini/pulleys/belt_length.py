"""Open-belt length and wrap angles for two pulleys.  Usage: python belt_length.py [d1] [d2] [centre_distance]"""
from __future__ import annotations
import math
import sys


def belt_length(d1: float, d2: float, centre: float) -> float:
    """Exact open-belt length for pulley diameters d1, d2 at the given centre distance."""
    if centre <= abs(d1 - d2) / 2:
        raise ValueError("centre distance too small")
    half = (d1 - d2) / 2
    return 2 * math.sqrt(centre**2 - half**2) + (math.pi / 2) * (d1 + d2) + (d1 - d2) * math.asin(half / centre)


def wrap_angles(d1: float, d2: float, centre: float) -> tuple[float, float]:
    """Wrap angles in degrees (small pulley, large pulley)."""
    s = math.asin(abs(d1 - d2) / (2 * centre))
    return math.degrees(math.pi - 2 * s), math.degrees(math.pi + 2 * s)


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    d1, d2, c = (a + [200.0, 100.0, 400.0][len(a):])[:3]
    print(f"belt length: {belt_length(d1, d2, c):.1f}")
    print("wrap (small, large): %.1f°, %.1f°" % wrap_angles(d1, d2, c))
