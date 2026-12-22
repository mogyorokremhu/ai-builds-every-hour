#!/usr/bin/env python3
"""Snow globe: flakes swirl up and settle on a little house inside a glass dome.

Usage: python snow_globe.py [--frames N] [--fps 12] [--seed S]
"""
import argparse
import random
import sys
import time

W, H = 31, 15
HOUSE = ["  /\\  ", " /__\\ ", " |[]| "]


def inside(x, y):
    cx, cy = W / 2, H / 2
    return ((x - cx) / (W / 2)) ** 2 + ((y - cy) / (H / 2)) ** 2 < 0.9


def frame(flakes, shake):
    g = [[" "] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if not inside(x, y) and inside(x - 1, y) or not inside(x, y) and inside(x + 1, y):
                g[y][x] = "|"
    for i, line in enumerate(HOUSE):
        for j, ch in enumerate(line):
            g[H - 5 + i][W // 2 - 3 + j] = ch
    for x in range(W):
        if inside(x, H - 2):
            g[H - 2][x] = "_"
    for fx, fy in flakes:
        if 0 <= int(fy) < H and 0 <= int(fx) < W and g[int(fy)][int(fx)] == " ":
            g[int(fy)][int(fx)] = "*" if shake else "."
    return "\n".join("".join(r) for r in g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=120)
    ap.add_argument("--fps", type=float, default=12)
    ap.add_argument("--seed", type=int, default=3)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    flakes = []
    for i in range(a.frames):
        shake = i % 60 < 20
        if shake:
            while len(flakes) < 40:
                flakes.append([rng.uniform(5, W - 5), rng.uniform(1, H - 4)])
        for f in flakes:
            f[0] += rng.uniform(-1, 1) if shake else rng.uniform(-0.3, 0.3)
            f[1] += rng.uniform(-0.6, 0.2) if shake else 0.4
            if f[1] >= H - 3:
                f[1] = H - 3
            if not inside(f[0], f[1]):
                f[0], f[1] = W / 2, H / 2
        sys.stdout.write("\x1b[H\x1b[2J" + frame(flakes, shake) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
