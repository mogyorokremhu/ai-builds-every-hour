#!/usr/bin/env python3
"""Jellyfish: bells pulse and drift upward trailing wavy tentacles.

Usage: python jellyfish.py [--frames N] [--fps 12] [--count 3] [--seed S]
"""
import argparse
import math
import random
import time

W, H = 70, 20


def draw(g, x, y, t):
    pulse = int(2 + math.sin(t * 2) * 1)
    for dx in range(-pulse - 2, pulse + 3):
        for dy, ch in ((0, "_"), (-1, "(" if dx < 0 else ")")):
            if abs(dx) == pulse + 2 and dy == 0:
                continue
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H and (dy == 0 or abs(dx) == pulse + 2):
                g[yy][xx] = ch
    for k in range(-1, 2):
        for j in range(1, 6):
            xx = x + k * 2 + int(round(math.sin(t * 3 + j * 0.9 + k)))
            if 0 <= xx < W and 0 <= y + j < H:
                g[y + j][xx] = "|" if j % 2 else ":"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=0)
    ap.add_argument("--fps", type=int, default=12)
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--seed", type=int, default=2)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    fish = [[rng.randrange(8, W - 8), rng.uniform(2, H), rng.uniform(0, 6)] for _ in range(a.count)]
    n = 0
    while a.frames == 0 or n < a.frames:
        g = [[" "] * W for _ in range(H)]
        t = n / a.fps
        for f in fish:
            f[1] -= 0.15 * (1 + math.sin(t * 2 + f[2]))
            if f[1] < -1:
                f[0], f[1] = rng.randrange(8, W - 8), H
            draw(g, f[0], int(f[1]), t + f[2])
        print("\x1b[H\x1b[2J" + "\n".join("".join(r) for r in g), flush=True)
        time.sleep(1 / a.fps)
        n += 1


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
