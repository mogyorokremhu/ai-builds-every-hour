"""Rope life vs sheave size: bending-fatigue rule of thumb.  Usage: python rope_wear.py [rope_dia_mm]"""
from __future__ import annotations
import sys


def relative_life(sheave_dia: float, rope_dia: float) -> float:
    """Relative fatigue life (1.0 at D/d = 40); life scales roughly with (D/d)^3 below that."""
    return (sheave_dia / rope_dia / 40) ** 3


def min_sheave(rope_dia: float, ratio: float = 18.0) -> float:
    return ratio * rope_dia


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    for ratio in (10, 18, 25, 40, 60):
        print(f"D/d={ratio:>2}  sheave {ratio * d:6.0f} mm  relative life {relative_life(ratio * d, d):6.2f}")
