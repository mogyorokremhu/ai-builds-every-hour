#!/usr/bin/env python3
"""Ferris wheel: a rotating wheel with swinging gondolas.

Usage: python ferris_wheel.py [--frames N] [--fps 15] [--spokes 8]
"""
import argparse
import math
import sys
import time

W, H = 61, 25


def frame(t, spokes=8):
    g = [[" "] * W for _ in range(H)]
    cx, cy, r = W // 2, 10, 9

    def put(x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < W and 0 <= y < H:
            g[y][x] = c

    for i in range(120):  # rim
        a = i / 120 * 2 * math.pi
        put(cx + 2 * r * math.cos(a), cy + r * math.sin(a), "o")
    for s in range(spokes):
        a = t + s * 2 * math.pi / spokes
        for k in range(r * 2):
            d = k / (r * 2)
            put(cx + 2 * r * d * math.cos(a), cy + r * d * math.sin(a), ".")
        gx, gy = cx + 2 * r * math.cos(a), cy + r * math.sin(a)
        put(gx, gy + 1, "|")
        for j, c in enumerate("[#]"):
            put(gx - 1 + j, gy + 2, c)
    put(cx, cy, "@")
    for k in range(1, H - cy - 1):  # A-frame support
        put(cx - k * 0.7, cy + k, "/")
        put(cx + k * 0.7, cy + k, "\\")
    for x in range(W):
        put(x, H - 1, "=")
    return "\n".join("".join(r).rstrip() for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=200)
    p.add_argument("--fps", type=float, default=15)
    p.add_argument("--spokes", type=int, default=8)
    a = p.parse_args()
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(f * 0.05, a.spokes) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
