"""Huzita-Hatori origami axioms 1-2 and 5-ish helpers: fold lines as geometry."""
from __future__ import annotations
import math

Point = tuple[float, float]


def axiom1(p: Point, q: Point) -> tuple[Point, Point]:
    """Fold line through two points."""
    return p, q


def axiom2(p: Point, q: Point) -> tuple[Point, Point]:
    """Fold that places p onto q: the perpendicular bisector."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    return (mx, my), (mx - dy, my + dx)


def reflect(pt: Point, a: Point, b: Point) -> Point:
    """Reflect pt across the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((pt[0] - a[0]) * dx + (pt[1] - a[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = a[0] + t * dx, a[1] + t * dy
    return 2 * fx - pt[0], 2 * fy - pt[1]


if __name__ == "__main__":
    a, b = axiom2((0, 0), (1, 1))
    print("bisector fold:", a, b)
    print("(0,0) reflects to", tuple(round(v, 6) for v in reflect((0, 0), a, b)))
