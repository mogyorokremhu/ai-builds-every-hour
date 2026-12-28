"""Parabolic mirror: rays parallel to the axis all pass through the focus (y = x^2 / 4f).

Usage: python parabolic_focus.py
"""
from __future__ import annotations
import math


def reflect_parallel_ray(x: float, f: float) -> tuple[float, float]:
    """Reflect a vertical ray hitting the parabola at x; return where it crosses the axis (x=0)."""
    y = x * x / (4 * f)
    slope = x / (2 * f)               # dy/dx at the hit point
    nx, ny = -slope, 1.0               # surface normal
    n = math.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    dx, dy = 0.0, -1.0                 # incoming direction (downwards)
    dot = dx * nx + dy * ny
    rx, ry = dx - 2 * dot * nx, dy - 2 * dot * ny
    if abs(rx) < 1e-12:
        return x, y
    t = -x / rx                        # reach x = 0
    return 0.0, y + t * ry


if __name__ == "__main__":
    f = 2.0
    print(f"parabola y = x^2/{4 * f:g}, focus at (0, {f})")
    for x in (0.5, 1, 2, 4, 6):
        ax, ay = reflect_parallel_ray(x, f)
        print(f"  ray at x={x:3}: crosses axis at y={ay:.6f}")
