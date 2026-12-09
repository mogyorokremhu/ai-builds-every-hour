#!/usr/bin/env python3
"""Meteor shower: streaks cross a starry sky with fading tails.

Usage: python meteor_shower.py [--frames N] [--fps 20] [--seed S]
"""
import argparse
import random
import time

W, H = 70, 18
TAIL = ".:-=+*"


def frame(stars, meteors):
    g = [[" "] * W for _ in range(H)]
    for x, y in stars:
        g[y][x] = "."
    for m in meteors:
        for k in range(len(TAIL)):
            x, y = int(m[0] - k * 1.6), int(m[1] - k * 0.6)
            if 0 <= x < W and 0 <= y < H:
                g[y][x] = TAIL[len(TAIL) - 1 - k] if k else "@"
    return "\n".join("".join(r) for r in g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=0)
    ap.add_argument("--fps", type=int, default=20)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    stars = [(rng.randrange(W), rng.randrange(H)) for _ in range(40)]
    meteors = []
    n = 0
    while a.frames == 0 or n < a.frames:
        if rng.random() < 0.12:
            meteors.append([rng.uniform(-5, W // 2), rng.uniform(0, H // 2)])
        for m in meteors:
            m[0] += 2.2
            m[1] += 0.8
        meteors = [m for m in meteors if m[0] - 10 < W and m[1] - 4 < H]
        print("\x1b[H\x1b[2J" + frame(stars, meteors), flush=True)
        time.sleep(1 / a.fps)
        n += 1


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
