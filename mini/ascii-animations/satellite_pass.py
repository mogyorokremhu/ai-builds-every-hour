#!/usr/bin/env python3
"""Satellite pass: a bright dot crosses a starry sky leaving a fading trail.

Usage: python satellite_pass.py [--frames N] [--fps 15]
"""
import argparse
import math
import sys
import time

W, H = 70, 14
TRAIL = "@+-.'"


def frame(i, total):
    grid = [[" "] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if (x * 31 + y * 17) % 41 == 0:
                grid[y][x] = "."
    for k in range(len(TRAIL)):
        p = (i - k * 1.5) / total
        if not 0 <= p <= 1:
            continue
        x = int(p * (W - 1))
        y = int(H - 2 - math.sin(p * math.pi) * (H - 4))
        grid[y][x] = TRAIL[k]
    return "\n".join("".join(r) for r in grid)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=90)
    ap.add_argument("--fps", type=float, default=15)
    a = ap.parse_args()
    for i in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(i, a.frames) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
