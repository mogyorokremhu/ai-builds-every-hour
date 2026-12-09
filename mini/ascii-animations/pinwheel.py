#!/usr/bin/env python3
"""Pinwheel: four vanes spin on a stick, speeding up and slowing down with the wind.

Usage: python pinwheel.py [--frames N] [--fps 20]
"""
import argparse
import math
import time

W, H, CX, CY, R = 41, 21, 20, 8, 7


def frame(angle):
    g = [[" "] * W for _ in range(H)]
    for y in range(CY + 1, H):
        g[y][CX] = "|"
    for v in range(4):
        base = angle + v * math.pi / 2
        for r in range(1, R + 1):
            for w in (0.0, 0.18):
                a = base + w * r / 3
                x, y = CX + int(round(r * 2 * math.cos(a))), CY + int(round(r * math.sin(a)))
                if 0 <= x < W and 0 <= y < H:
                    g[y][x] = "#" if w == 0 else "+"
    g[CY][CX] = "O"
    return "\n".join("".join(r) for r in g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=0)
    ap.add_argument("--fps", type=int, default=20)
    a = ap.parse_args()
    angle, n = 0.0, 0
    while a.frames == 0 or n < a.frames:
        wind = 0.15 + 0.12 * math.sin(n / 25)
        angle += wind
        print("\x1b[H\x1b[2J" + frame(angle), flush=True)
        time.sleep(1 / a.fps)
        n += 1


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
