"""Maurer rose: join points on a rose curve r = sin(n*t) every d degrees to make woven petals.
python ascii_rose_petals.py [n] [d]"""
import math
import sys


def line(grid, x0, y0, x1, y1, ch="o"):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for s in range(steps + 1):
        u = s / steps
        x, y = round(x0 + (x1 - x0) * u), round(y0 + (y1 - y0) * u)
        if 0 <= y < len(grid) and 0 <= x < len(grid[0]):
            grid[y][x] = ch


def main(n: int = 4, d: int = 29, w: int = 66, h: int = 32) -> None:
    grid = [[" "] * w for _ in range(h)]
    prev = None
    for k in range(361):
        t = math.radians(k * d)
        r = math.sin(n * t)
        x = w / 2 + r * math.cos(t) * (w / 2 - 2)
        y = h / 2 - r * math.sin(t) * (h / 2 - 2)
        if prev:
            line(grid, *prev, x, y)
        prev = (x, y)
    print("\n".join("".join(row).rstrip() for row in grid))


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:3]]
    main(*args)
