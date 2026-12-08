"""Cycloid arches: a point on a rolling circle traces repeated arches.
python ascii_cycloid.py [arches]"""
import math
import sys


def main(arches: int = 3, w: int = 72, h: int = 16) -> None:
    grid = [[" "] * w for _ in range(h)]
    r = w / (2 * math.pi * arches)
    for i in range(4000):
        t = i / 4000 * 2 * math.pi * arches
        x = r * (t - math.sin(t))
        y = r * (1 - math.cos(t))
        cx, cy = int(x), int(y / (2 * r) * (h - 1))
        if 0 <= cx < w and 0 <= cy < h:
            grid[h - 1 - cy][cx] = "*"
    print("\n".join("".join(row) for row in grid))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
