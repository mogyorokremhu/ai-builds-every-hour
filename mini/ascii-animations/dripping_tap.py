#!/usr/bin/env python3
"""Dripping tap: drops form, fall, splash into a basin and send out ripples.

Usage: python dripping_tap.py [--frames N] [--fps 15]
"""
import argparse
import time

W, H = 31, 14
PERIOD = 24


def frame(f):
    g = [[" "] * W for _ in range(H)]
    cx = W // 2
    for x in range(cx - 4, cx + 1): g[0][x] = "="
    ph = f % PERIOD
    if ph < 10:
        g[1][cx] = "(" if ph < 5 else "o"
    elif ph < 18:
        y = 1 + int((ph - 10) ** 2 / 64 * (H - 4)) + 1
        g[min(y, H - 3)][cx] = "o"
    else:
        r = ph - 18
        y = H - 2
        for dx in (-r, r):
            x = cx + dx
            if 0 <= x < W: g[y][x] = "~"
        if r == 0: g[y - 1][cx] = "*"
    for x in range(W):
        g[H - 1][x] = "_"
        if g[H - 2][x] == " ": g[H - 2][x] = "~" if (x + f // 3) % 4 == 0 else " "
    return "\n".join("".join(r) for r in g)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=15)
    a = p.parse_args()
    i = 0
    try:
        while a.frames == 0 or i < a.frames:
            print("\x1b[H\x1b[2J" + frame(i), flush=True)
            time.sleep(1 / a.fps); i += 1
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
