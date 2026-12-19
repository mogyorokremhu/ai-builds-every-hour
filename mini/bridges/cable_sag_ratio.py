"""Parabolic cable sag: horizontal tension, end tension and cable length from span, sag and load."""
from __future__ import annotations
import math


def horizontal_tension(w: float, span: float, sag: float) -> float:
    """H = w L^2 / (8 d) for a uniformly loaded parabolic cable (w in kN/m, L and d in m)."""
    return w * span ** 2 / (8 * sag)


def end_tension(w: float, span: float, sag: float) -> float:
    """Tension at the supports: sqrt(H^2 + (wL/2)^2)."""
    return math.hypot(horizontal_tension(w, span, sag), w * span / 2)


def cable_length(span: float, sag: float) -> float:
    """Series approximation L (1 + 8/3 (d/L)^2 - 32/5 (d/L)^4)."""
    r = sag / span
    return span * (1 + 8 / 3 * r ** 2 - 32 / 5 * r ** 4)


if __name__ == "__main__":
    print("sag/L   H (kN)   Tmax (kN)  length (m)")
    for ratio in (0.05, 0.08, 0.10, 0.12):
        d = 200 * ratio
        print(f"{ratio:5.2f} {horizontal_tension(40, 200, d):9.0f} {end_tension(40, 200, d):9.0f} {cable_length(200, d):10.2f}")
