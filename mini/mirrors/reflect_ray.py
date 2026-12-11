"""Reflect a ray off straight mirror segments in 2D and print the path.

Usage: python reflect_ray.py
"""
from __future__ import annotations

import math

Vec = tuple[float, float]


def reflect(d: Vec, mirror: tuple[Vec, Vec]) -> Vec:
    """Reflect direction d about the mirror line: d' = d - 2(d.n)n."""
    (x1, y1), (x2, y2) = mirror
    nx, ny = y1 - y2, x2 - x1
    n = math.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    dot = d[0] * nx + d[1] * ny
    return (d[0] - 2 * dot * nx, d[1] - 2 * dot * ny)


def hit(p: Vec, d: Vec, mirror: tuple[Vec, Vec]) -> float | None:
    """Distance t>0 along the ray p + t*d to the mirror segment, or None."""
    (x1, y1), (x2, y2) = mirror
    ex, ey = x2 - x1, y2 - y1
    den = d[0] * ey - d[1] * ex
    if abs(den) < 1e-12:
        return None
    t = ((x1 - p[0]) * ey - (y1 - p[1]) * ex) / den
    u = ((x1 - p[0]) * d[1] - (y1 - p[1]) * d[0]) / den
    return t if t > 1e-9 and 0 <= u <= 1 else None


def trace(p: Vec, d: Vec, mirrors: list[tuple[Vec, Vec]], bounces: int = 6) -> list[Vec]:
    path = [p]
    for _ in range(bounces):
        best = None
        for m in mirrors:
            t = hit(p, d, m)
            if t is not None and (best is None or t < best[0]):
                best = (t, m)
        if best is None:
            path.append((p[0] + d[0] * 20, p[1] + d[1] * 20))
            break
        t, m = best
        p = (p[0] + d[0] * t, p[1] + d[1] * t)
        path.append(p)
        d = reflect(d, m)
    return path


if __name__ == "__main__":
    box = [((0, 0), (10, 0)), ((10, 0), (10, 6)), ((10, 6), (0, 6)), ((0, 6), (0, 0))]
    for i, (x, y) in enumerate(trace((1, 1), (0.8, 0.45), box, 8)):
        print(f"{i}: ({x:6.2f}, {y:6.2f})")
