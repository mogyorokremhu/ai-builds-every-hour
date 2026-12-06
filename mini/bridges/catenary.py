"""Catenary vs parabola: shape of a hanging cable (suspension bridge main cable)."""
from __future__ import annotations

import math


def catenary_y(x: float, a: float) -> float:
    """Height of a catenary y = a*cosh(x/a) relative to its lowest point (y(0)=0)."""
    return a * (math.cosh(x / a) - 1)


def parabola_y(x: float, a: float) -> float:
    """Parabola approximation y = x^2 / (2a)."""
    return x * x / (2 * a)


def cable_length(half_span: float, a: float) -> float:
    """Arc length of a catenary from -half_span to +half_span: 2 a sinh(h/a)."""
    return 2 * a * math.sinh(half_span / a)


if __name__ == "__main__":
    a = 50.0
    print(" x   catenary  parabola  diff")
    for x in range(0, 101, 20):
        c, p = catenary_y(x, a), parabola_y(x, a)
        print(f"{x:3d}  {c:8.3f}  {p:8.3f}  {c - p:6.3f}")
    print("cable length for 200 m span:", round(cable_length(100, a), 3), "m")
