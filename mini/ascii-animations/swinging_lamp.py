#!/usr/bin/env python3
"""Swinging lamp: a hanging lamp swings on a cord and lights the floor under it.

Usage: python swinging_lamp.py [--frames N] [--fps 20]
"""
import argparse
import math
import time

W, H = 61, 18


def frame(t):
    g = [[" "] * W for _ in range(H)]
    px, py, L = W // 2, 0, 12
    ang = 0.8 * math.cos(t * 2.2)
    lx, ly = px + L * math.sin(ang) * 2, py + L * math.cos(ang)
    for k in range(int(L * 2)):
        u = k / (L * 2)
        x, y = int(px + (lx - px) * u), int(py + (ly - py) * u)
        if 0 <= x < W and 0 <= y < H: g[y][x] = "."
    for dx in (-1, 0, 1):
        x = int(lx) + dx
        if 0 <= x < W and int(ly) < H: g[int(ly)][x] = "@"
    for x in range(W):
        d = abs(x - lx) / 20
        g[H - 1][x] = "#" if d < 0.3 else "=" if d < 0.6 else "-" if d < 1 else "_"
    return "\n".join("".join(r) for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=20)
    a = p.parse_args()
    i = 0
    try:
        while a.frames == 0 or i < a.frames:
            print("\x1b[H\x1b[2J" + frame(i / a.fps), flush=True)
            time.sleep(1 / a.fps); i += 1
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
