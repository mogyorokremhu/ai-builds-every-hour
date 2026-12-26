#!/usr/bin/env python3
"""Rope swing: a weight on a rope swinging as a pendulum with damping.

Usage: python rope_swing.py [--frames N] [--fps 15]
"""
import argparse
import math
import sys
import time

W, H = 61, 16


def frame(t):
    angle = 0.9 * math.exp(-t * 0.08) * math.cos(t * 2.2)
    ox, oy = W // 2, 0
    length = H - 2
    grid = [[" "] * W for _ in range(H)]
    for i in range(W):
        grid[0][i] = "="
    for s in range(length * 2):
        r = s / 2
        x = int(round(ox + math.sin(angle) * r * 2))
        y = int(round(oy + math.cos(angle) * r))
        if 0 <= x < W and 0 <= y < H and grid[y][x] == " ":
            grid[y][x] = ":"
    bx = int(round(ox + math.sin(angle) * length * 2))
    by = int(round(oy + math.cos(angle) * length))
    if 0 <= bx < W and 0 <= by < H:
        grid[by][bx] = "O"
    return "\n".join("".join(r) for r in grid)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=150)
    p.add_argument("--fps", type=float, default=15)
    a = p.parse_args()
    for n in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(n / a.fps) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
