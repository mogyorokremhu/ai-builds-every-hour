"""Involute gear tooth profile as an ASCII plot of one tooth flank."""
from __future__ import annotations
import math


def involute_points(base_radius: float, steps: int = 12, max_angle: float = 1.0):
    """Points (x, y) of an involute of a circle: unwind a string from the base circle."""
    pts = []
    for i in range(steps + 1):
        t = max_angle * i / steps
        pts.append((base_radius * (math.cos(t) + t * math.sin(t)),
                    base_radius * (math.sin(t) - t * math.cos(t))))
    return pts


def plot(pts, w: int = 50, h: int = 18) -> str:
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    grid = [[" "] * w for _ in range(h)]
    for x, y in pts:
        c = int((x - min(xs)) / (max(xs) - min(xs) or 1) * (w - 1))
        r = h - 1 - int((y - min(ys)) / (max(ys) - min(ys) or 1) * (h - 1))
        grid[r][c] = "*"
    return "\n".join("".join(row) for row in grid)


if __name__ == "__main__":
    print(plot(involute_points(10.0, 40, 1.2)))
