#!/usr/bin/env python3
"""Vortex: particles spiral into a swirling sink and respawn at the rim.

Usage: python vortex.py [--frames N] [--fps 25] [--count 160] [--seed 1] [--no-color]
"""
import argparse
import math
import random
import sys
import time

CHARS = ".:*o+"


def spawn(rng):
    return [rng.uniform(0, 2 * math.pi), rng.uniform(0.7, 1.0), rng.randrange(len(CHARS))]


def advance(p, rng, dt=0.04):
    ang, r, c = p
    ang += dt * (1.5 / max(r, 0.12))   # faster swirl nearer the centre
    r -= dt * 0.25
    if r < 0.04:
        return spawn(rng)
    return [ang, r, c]


def render(parts, w, h, color):
    grid = [[" "] * w for _ in range(h)]
    heat = [[0.0] * w for _ in range(h)]
    for ang, r, c in parts:
        x = int(w / 2 + math.cos(ang) * r * (w / 2 - 1))
        y = int(h / 2 + math.sin(ang) * r * (h / 2 - 1))
        if 0 <= x < w and 0 <= y < h:
            grid[y][x] = CHARS[c] if r > 0.35 else "@"
            heat[y][x] = 1 - r
    lines = []
    for y in range(h):
        if color:
            s = "".join(f"\x1b[38;5;{232 + int(heat[y][x] * 23)}m{grid[y][x]}" if grid[y][x] != " " else " "
                        for x in range(w))
            lines.append(s + "\x1b[0m")
        else:
            lines.append("".join(grid[y]))
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=25)
    p.add_argument("--count", type=int, default=160)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--width", type=int, default=70)
    p.add_argument("--height", type=int, default=24)
    p.add_argument("--no-color", action="store_true")
    a = p.parse_args()
    rng = random.Random(a.seed)
    parts = [spawn(rng) for _ in range(a.count)]
    for q in parts:
        q[1] = rng.uniform(0.05, 1.0)
    n = 0
    try:
        while a.frames == 0 or n < a.frames:
            parts = [advance(q, rng) for q in parts]
            sys.stdout.write("\x1b[H\x1b[2J" + render(parts, a.width, a.height, not a.no_color) + "\n")
            sys.stdout.flush()
            n += 1
            time.sleep(1 / a.fps)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
