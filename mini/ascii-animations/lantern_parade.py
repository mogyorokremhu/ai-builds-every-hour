#!/usr/bin/env python3
"""Lantern parade: paper lanterns drift upward, swaying and glowing.

Usage: python lantern_parade.py [--frames N] [--fps 12] [--seed S]
"""
import argparse
import math
import random
import sys
import time

W, H = 60, 20


def frame(lanterns, t):
    grid = [[" "] * W for _ in range(H)]
    for x0, y, ph, g in lanterns:
        x = int(x0 + math.sin(t * 0.5 + ph) * 2)
        yy = int(y)
        for dy, row in enumerate((" ^ ", "(" + g + ")", " v ")):
            for dx, c in enumerate(row):
                if 0 <= yy + dy < H and 0 <= x + dx < W and c != " ":
                    grid[yy + dy][x + dx] = c
    return "\n".join("".join(r) for r in grid)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=300)
    p.add_argument("--fps", type=float, default=12)
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args()
    rng = random.Random(a.seed)
    lanterns = [[rng.uniform(2, W - 5), rng.uniform(0, H), rng.uniform(0, 6.28), rng.choice("*@o")] for _ in range(9)]
    for f in range(a.frames):
        for l in lanterns:
            l[1] -= 0.25
            if l[1] < -3:
                l[0], l[1] = rng.uniform(2, W - 5), H
        sys.stdout.write("\x1b[H\x1b[2J" + frame(lanterns, f * 0.2) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
