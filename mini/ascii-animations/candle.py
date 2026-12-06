#!/usr/bin/env python3
"""Candle: a flickering flame on a melting stick of wax.

Usage: python candle.py [--frames N] [--fps 12] [--seed S]
"""
import argparse
import math
import random
import sys
import time

H = 14


def frame(t, rng):
    sway = math.sin(t * 1.3) * 0.8 + rng.uniform(-0.6, 0.6)
    height = 4 + int(rng.uniform(0, 1.6))
    flame = []
    for i in range(height):
        off = int(round(sway * i / height * 2))
        glyph = "O" if i == 0 else "0" if i < 2 else "o" if i < height - 1 else "."
        flame.append(" " * (7 + off) + glyph)
    flame.reverse()
    pad = [" " * 7] * (6 - height)
    body = [" " * 7 + "|", " " * 6 + "[#]"] + [" " * 5 + "|###|"] * 3 + [" " * 4 + "\\_____/"]
    return "\n".join(pad + flame + body)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=200)
    p.add_argument("--fps", type=float, default=12)
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args()
    rng = random.Random(a.seed)
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(f * 0.2, rng) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
