"""Euler buckling load of a pin-ended column (e.g. a bridge strut): P = pi^2 E I / (K L)^2."""
from __future__ import annotations

import math

K_FACTORS = {"pinned-pinned": 1.0, "fixed-free": 2.0, "fixed-pinned": 0.7, "fixed-fixed": 0.5}


def buckling_load(E: float, I: float, L: float, k: float = 1.0) -> float:
    """Critical load in N for E (Pa), I (m^4), length L (m), effective length factor k."""
    return math.pi ** 2 * E * I / (k * L) ** 2


def slenderness(L: float, r: float, k: float = 1.0) -> float:
    """Slenderness ratio kL/r."""
    return k * L / r


if __name__ == "__main__":
    E, I, L = 200e9, 8.0e-6, 5.0  # steel, I-section, 5 m
    for name, k in K_FACTORS.items():
        print(f"{name:14s} k={k:3.1f}  Pcr = {buckling_load(E, I, L, k) / 1000:9.1f} kN")
