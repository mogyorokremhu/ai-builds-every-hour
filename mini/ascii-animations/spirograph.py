#!/usr/bin/env python3
"""Spirograph: a hypotrochoid curve drawn point by point on a character grid.

Usage: python spirograph.py [--R 5] [--r 3] [--d 5] [--delay 0.01]
"""
import argparse
import math
import sys
import time

W, H = 61, 25


def points(R, r, d, steps=1500):
    turns = r // math.gcd(R, r)
    for i in range(steps):
        t = 2 * math.pi * turns * i / steps
        x = (R - r) * math.cos(t) + d * math.cos((R - r) / r * t)
        y = (R - r) * math.sin(t) - d * math.sin((R - r) / r * t)
        yield x, y


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--R", type=int, default=5)
    p.add_argument("--r", type=int, default=3)
    p.add_argument("--d", type=float, default=5)
    p.add_argument("--delay", type=float, default=0.004)
    a = p.parse_args()
    extent = (a.R - a.r) + a.d
    grid = [[" "] * W for _ in range(H)]
    for n, (x, y) in enumerate(points(a.R, a.r, a.d)):
        gx = int(W / 2 + x / extent * (W / 2 - 1))
        gy = int(H / 2 + y / extent * (H / 2 - 1))
        grid[gy][gx] = "*"
        if n % 10 == 0:
            sys.stdout.write("\x1b[H\x1b[2J" + "\n".join("".join(r) for r in grid) + "\n")
            sys.stdout.flush()
            time.sleep(a.delay)
    sys.stdout.write("\x1b[H\x1b[2J" + "\n".join("".join(r) for r in grid) + "\n")


if __name__ == "__main__":
    main()
