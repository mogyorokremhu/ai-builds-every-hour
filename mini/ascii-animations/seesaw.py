#!/usr/bin/env python3
"""Seesaw: a plank pivots on a fulcrum as two kids of different weights bounce, shifting the balance.

Usage: python seesaw.py [--frames N] [--fps 12] [--left 30] [--right 45]
"""
import argparse
import math
import sys
import time

W, H = 50, 14
PIVOT = 25


def render(f, left_w, right_w):
    # torque ratio sets the mean tilt; a bounce term makes the kids push off
    mean = (left_w - right_w) / (left_w + right_w)
    tilt = max(-1.0, min(1.0, mean * 1.5 + 0.5 * math.sin(f * 0.25)))
    g = [[" "] * W for _ in range(H)]
    for y in range(H - 4, H - 1):
        w = y - (H - 5)
        for x in range(PIVOT - w, PIVOT + w + 1):
            g[y][x] = "^" if y == H - 4 else "#"
    for x in range(W):
        g[H - 1][x] = "_"
    for x in range(-20, 21):
        y = H - 5 - int(round(tilt * x / 4))
        px = PIVOT + x
        if 0 <= px < W and 0 <= y < H:
            g[y][px] = "="
    for side, label in ((-20, f"L{left_w}"), (20, f"R{right_w}")):
        y = H - 5 - int(round(tilt * side / 4)) - 1
        px = PIVOT + side
        for i, ch in enumerate(label):
            if 0 <= y < H and 0 <= px + i - 1 < W:
                g[y][px + i - 1] = ch
        if 0 <= y - 1 < H and 0 <= px < W:
            g[y - 1][px] = "o"
    return "\n".join("".join(r) for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=150)
    p.add_argument("--fps", type=float, default=12)
    p.add_argument("--left", type=int, default=30)
    p.add_argument("--right", type=int, default=45)
    a = p.parse_args()
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + render(f, a.left, a.right) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
