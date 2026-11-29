"""Worley (cellular) noise: distance to the nearest feature point, as ASCII. Usage: python worley.py [seed]"""
import math
import random
import sys

SHADES = "@%#*+=-:. "


def points(seed: int, cells: int) -> dict[tuple[int, int], tuple[float, float]]:
    rng = random.Random(seed)
    return {(i, j): (i + rng.random(), j + rng.random()) for i in range(-1, cells + 1) for j in range(-1, cells + 1)}


def worley(pts, x: float, y: float) -> float:
    """Distance from (x, y) to the closest feature point (searches the 3x3 neighbourhood)."""
    cx, cy = int(x // 1), int(y // 1)
    return min(
        math.dist((x, y), pts[(cx + dx, cy + dy)])
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
        if (cx + dx, cy + dy) in pts
    )


def render(seed: int = 5, w: int = 64, h: int = 24, cells: int = 8) -> str:
    pts = points(seed, cells)
    rows = []
    for j in range(h):
        row = ""
        for i in range(w):
            d = worley(pts, i / w * cells, j / h * cells)
            row += SHADES[min(len(SHADES) - 1, int(d * 1.4 * len(SHADES)))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    print(render(int(sys.argv[1]) if len(sys.argv) > 1 else 5))
