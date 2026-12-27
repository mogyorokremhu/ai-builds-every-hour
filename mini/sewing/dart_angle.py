"""Bust dart geometry: dart legs and wedge angle from width and length.

Usage: python dart_angle.py [width_cm] [length_cm]
A dart is an isosceles triangle: opening `width` at the edge, apex `length` away.
"""
import math
import sys


def dart_angle_deg(width: float, length: float) -> float:
    return math.degrees(2 * math.atan((width / 2) / length))


def leg_length(width: float, length: float) -> float:
    return math.hypot(width / 2, length)


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
    l = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    print(f"dart {w:g} x {l:g} cm: wedge angle {dart_angle_deg(w, l):.1f} deg, legs {leg_length(w, l):.2f} cm each")
