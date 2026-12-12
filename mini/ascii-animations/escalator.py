#!/usr/bin/env python3
"""Escalator: steps ride a diagonal belt while passengers hop on at the bottom and off at the top.

Usage: python escalator.py [--frames N] [--fps 10] [--seed S]
"""
import argparse
import random
import sys
import time

W, H = 40, 14


def render(offset, riders):
    grid = [[" "] * W for _ in range(H)]
    # belt: a diagonal of step glyphs that scroll up-right
    for k in range(-2, W):
        x = k + offset % 3
        y = H - 2 - x // 2
        if 0 <= x < W and 0 <= y < H:
            grid[y][x] = "_" if (k % 3) else "|"
    for pos in riders:
        x = int(pos)
        y = H - 3 - x // 2
        if 0 <= x < W and 0 <= y < H:
            grid[y][x] = "o"
            if y + 1 < H:
                grid[y + 1][x] = "A"
    return "\n".join("".join(r) for r in grid)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=120)
    p.add_argument("--fps", type=float, default=10)
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args()
    rng = random.Random(a.seed)
    riders = []
    for f in range(a.frames):
        if rng.random() < 0.15:
            riders.append(0.0)
        riders = [r + 1 for r in riders if r + 1 < W - 2]
        sys.stdout.write("\x1b[H\x1b[2J" + render(f, riders) + f"\nriders on board: {len(riders)}\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
