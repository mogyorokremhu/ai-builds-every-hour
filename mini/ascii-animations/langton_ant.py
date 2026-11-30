#!/usr/bin/env python3
"""Langton's ant: a tiny rule that builds a highway out of chaos.

On a white cell turn right, on black turn left; flip the cell; step forward.
Usage: python langton_ant.py [--frames N] [--fps 30] [--steps 20] [--width 70] [--height 24]
"""
import argparse
import sys
import time


def step(grid, ant, w, h):
    x, y, d = ant
    if grid[y][x]:
        d = (d - 1) % 4
    else:
        d = (d + 1) % 4
    grid[y][x] ^= 1
    dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[d]
    return ((x + dx) % w, (y + dy) % h, d)


def render(grid, ant):
    rows = []
    for y, row in enumerate(grid):
        rows.append("".join(
            "@" if (x, y) == ant[:2] else ("#" if c else " ")
            for x, c in enumerate(row)))
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=30)
    p.add_argument("--steps", type=int, default=20, help="ant steps per frame")
    p.add_argument("--width", type=int, default=70)
    p.add_argument("--height", type=int, default=24)
    a = p.parse_args()
    grid = [[0] * a.width for _ in range(a.height)]
    ant = (a.width // 2, a.height // 2, 0)
    n = 0
    try:
        while a.frames == 0 or n < a.frames:
            for _ in range(a.steps):
                ant = step(grid, ant, a.width, a.height)
            sys.stdout.write("\x1b[H\x1b[2J" + render(grid, ant) +
                             f"\nstep {(n + 1) * a.steps}\n")
            sys.stdout.flush()
            n += 1
            time.sleep(1 / a.fps)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
