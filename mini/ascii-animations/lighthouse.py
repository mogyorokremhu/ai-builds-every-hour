#!/usr/bin/env python3
"""Lighthouse: a beam sweeps across a night sea with twinkling stars.

Usage: python lighthouse.py [--frames N] [--fps 15] [--seed 1]
"""
import argparse
import math
import random
import sys
import time

W, H = 70, 20


def frame(t, stars):
    g = [[" "] * W for _ in range(H)]
    for x, y in stars:
        if math.sin(t * 2 + x) > -0.3:
            g[y][x] = "."
    lx, ly = 12, 8
    ang = math.sin(t * 0.6) * 0.5  # beam sweeps +-0.5 rad about horizontal
    for k in range(3, W - lx):
        for off in (-0.08, 0, 0.08):
            x = lx + k
            y = ly + math.tan(ang + off) * k * 0.5
            if 0 <= int(y) < H and x < W:
                g[int(y)][x] = "-" if off == 0 else "~"
    for y in range(ly + 1, H - 4):  # tower narrows upward
        w = 1 + (y - ly) // 3
        for x in range(lx - w, lx + w + 1):
            g[y][x] = "#" if (y // 2) % 2 else "="
    g[ly][lx] = "*"
    g[ly - 1][lx - 1:lx + 2] = list("^^^")
    for y in range(H - 4, H):
        for x in range(W):
            if y == H - 4 and x < 24:
                g[y][x] = "M"
            elif y > H - 4 and x >= 24:
                g[y][x] = "~" if (x + y + int(t * 4)) % 3 else "-"
            elif y > H - 4:
                g[y][x] = "M"
    return "\n".join("".join(r).rstrip() for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=200)
    p.add_argument("--fps", type=float, default=15)
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    rnd = random.Random(a.seed)
    stars = [(rnd.randrange(W), rnd.randrange(0, 6)) for _ in range(25)]
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(f * 0.1, stars) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
