"""Rough local scour depth at a bridge pier (CSU/HEC-18 style equation)."""
from __future__ import annotations
import math


def scour_depth(y1: float, width: float, velocity: float, k1: float = 1.0) -> float:
    """Scour depth ys (m): ys = 2.0 * K1 * y1 * (a/y1)^0.65 * Fr^0.43 for flow depth y1, pier width a."""
    fr = velocity / math.sqrt(9.81 * y1)
    return 2.0 * k1 * y1 * (width / y1) ** 0.65 * fr ** 0.43


if __name__ == "__main__":
    for shape, k1 in (("square", 1.1), ("round", 1.0), ("sharp", 0.9)):
        print(f"{shape:7s} pier 2 m wide, 4 m deep, 2.5 m/s: scour {scour_depth(4, 2, 2.5, k1):.2f} m")
    print("\nvelocity sweep (round pier):")
    for v in (1, 2, 3, 4):
        d = scour_depth(4, 2, v)
        print(f"{v} m/s  {d:5.2f} m  " + "#" * int(d * 5))
