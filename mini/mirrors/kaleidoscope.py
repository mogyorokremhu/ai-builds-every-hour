"""ASCII kaleidoscope: random wedge mirrored with N-fold dihedral symmetry.

Usage: python kaleidoscope.py [folds] [seed]
"""
from __future__ import annotations

import math
import random
import sys


def render(folds: int = 6, size: int = 21, seed: int = 1) -> list[str]:
    rng = random.Random(seed)
    glyphs = " .:*o#@+"
    blobs = [(rng.uniform(2, size / 2 - 2), rng.uniform(0, math.pi / folds), rng.uniform(1, 3), rng.choice(glyphs[1:]))
             for _ in range(5)]
    half = size // 2
    rows = []
    for y in range(-half, half + 1):
        row = []
        for x in range(-half, half + 1):
            r, a = math.hypot(x, y * 2), math.atan2(y * 2, x) % (2 * math.pi)
            sector = 2 * math.pi / folds
            a %= sector
            if a > sector / 2:           # mirror the second half of each sector
                a = sector - a
            px, py = r * math.cos(a), r * math.sin(a)
            ch = " "
            for br, ba, rad, g in blobs:
                if math.hypot(px - br * math.cos(ba), py - br * math.sin(ba)) < rad * 1.6:
                    ch = g
            row.append(ch)
        rows.append("".join(row))
    return rows


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    s = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    print("\n".join(render(n, seed=s)))
