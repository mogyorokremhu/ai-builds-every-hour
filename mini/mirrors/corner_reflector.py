"""Corner reflector: two perpendicular mirrors return any ray antiparallel to itself.

Usage: python corner_reflector.py
"""
from __future__ import annotations
import math


def bounce(d: tuple[float, float]) -> tuple[float, float]:
    """Hit the x=0 wall then the y=0 wall: flips both components."""
    dx, dy = d
    dx = -dx          # first mirror (vertical)
    dy = -dy          # second mirror (horizontal)
    return dx, dy


if __name__ == "__main__":
    for deg in (10, 35, 60, 80):
        a = math.radians(deg + 180)
        d = (math.cos(a), math.sin(a))
        out = bounce(d)
        back = math.degrees(math.atan2(out[1], out[0])) % 360
        print(f"in {deg + 180:3d} deg -> out {back:6.1f} deg (reverse of input)")
