#!/usr/bin/env python3
"""Drawbridge: a bridge deck lifts to let a sailboat pass, then lowers again, in a repeating cycle.

Usage: python drawbridge.py [--frames N] [--fps 10]
"""
import argparse
import math
import sys
import time

W, H = 60, 16
WATER_Y = 12
LEFT, RIGHT = 18, 42


def render(f):
    cycle = f % 120
    # deck angle in 0..1 (0 flat, 1 raised): up 20-40, hold 40-80, down 80-100
    if cycle < 20:
        lift = 0.0
    elif cycle < 40:
        lift = (cycle - 20) / 20
    elif cycle < 80:
        lift = 1.0
    elif cycle < 100:
        lift = 1 - (cycle - 80) / 20
    else:
        lift = 0.0
    g = [[" "] * W for _ in range(H)]
    for x in range(W):
        g[WATER_Y][x] = "~" if (x + f // 3) % 4 else "-"
        g[WATER_Y + 1][x] = "~" if (x - f // 3) % 5 else " "
    for y in range(5, WATER_Y):
        g[y][LEFT - 3] = g[y][RIGHT + 3] = "#"
    half = (RIGHT - LEFT) // 2
    for side in (-1, 1):
        base = LEFT if side < 0 else RIGHT
        for k in range(half):
            ang = lift * math.pi / 2.1
            x2 = base + int(k * math.cos(ang)) * (1 if side < 0 else -1)
            y = 6 - int(k * math.sin(ang))
            if 0 <= x2 < W and 0 <= y < H:
                g[y][x2] = "="
    # sailboat crosses while the deck is up
    bx = int((f % 120 - 30) * W / 60) - 4
    if lift > 0.8:
        for i, row in enumerate([" /|", "/_|_", "\\___/"]):
            for j, ch in enumerate(row):
                x, y = bx + j, WATER_Y - 3 + i
                if ch != " " and 0 <= x < W and 0 <= y < H:
                    g[y][x] = ch
    return "\n".join("".join(r) for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=240)
    p.add_argument("--fps", type=float, default=10)
    a = p.parse_args()
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + render(f) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
