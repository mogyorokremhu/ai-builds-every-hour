"""Suspension cable tension for a parabolic cable under a uniform deck load."""
from __future__ import annotations

import math


def horizontal_tension(w: float, span: float, sag: float) -> float:
    """H = w L^2 / (8 d)."""
    return w * span ** 2 / (8 * sag)


def max_tension(w: float, span: float, sag: float) -> float:
    """Tension at the towers: sqrt(H^2 + (wL/2)^2)."""
    h = horizontal_tension(w, span, sag)
    return math.hypot(h, w * span / 2)


def cable_angle_deg(w: float, span: float, sag: float) -> float:
    """Cable angle to horizontal at the towers (degrees)."""
    return math.degrees(math.atan2(w * span / 2, horizontal_tension(w, span, sag)))


if __name__ == "__main__":
    w, span = 50_000.0, 400.0
    for ratio in (0.05, 0.08, 0.10, 0.12):
        d = span * ratio
        print(f"sag/span {ratio:.2f}: H={horizontal_tension(w, span, d)/1e6:6.1f} MN  "
              f"Tmax={max_tension(w, span, d)/1e6:6.1f} MN  angle={cable_angle_deg(w, span, d):4.1f} deg")
