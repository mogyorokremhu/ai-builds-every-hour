#!/usr/bin/env python3
"""Bouncing dots: several balls with gravity bounce off the floor and walls.

Usage: python bouncing_dots.py [--frames N] [--fps 20] [--n 6] [--seed 1]
"""
import argparse
import random
import time

W, H = 60, 16


def step(balls, dt=0.1, g=18.0, e=0.85):
    for b in balls:
        b[3] += g * dt
        b[0] += b[2] * dt
        b[1] += b[3] * dt
        if b[0] < 0 or b[0] > W - 1:
            b[0] = min(max(b[0], 0), W - 1); b[2] *= -1
        if b[1] > H - 1:
            b[1] = H - 1; b[3] *= -e
            if abs(b[3]) < 1.5: b[3] = -8.0  # keep the demo lively


def render(balls):
    g = [[" "] * W for _ in range(H)]
    for x, y, _, _ in balls:
        g[int(y)][int(x)] = "o"
    return "\n".join("".join(r) for r in g) + "\n" + "=" * W


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=20)
    p.add_argument("--n", type=int, default=6)
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    r = random.Random(a.seed)
    balls = [[r.uniform(0, W - 1), r.uniform(0, 6), r.uniform(-8, 8), 0.0] for _ in range(a.n)]
    i = 0
    try:
        while a.frames == 0 or i < a.frames:
            step(balls)
            print("\x1b[H\x1b[2J" + render(balls), flush=True)
            time.sleep(1 / a.fps); i += 1
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
