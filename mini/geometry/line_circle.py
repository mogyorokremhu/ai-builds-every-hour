"""Intersection of a line segment with a circle."""
from __future__ import annotations

import math


def segment_circle(p, q, center, r):
    """Return list of intersection points of segment pq with the circle."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    fx, fy = p[0] - center[0], p[1] - center[1]
    a = dx * dx + dy * dy
    b = 2 * (fx * dx + fy * dy)
    c = fx * fx + fy * fy - r * r
    disc = b * b - 4 * a * c
    if a == 0 or disc < 0:
        return []
    s = math.sqrt(disc)
    ts = sorted({(-b - s) / (2 * a), (-b + s) / (2 * a)})
    return [(p[0] + t * dx, p[1] + t * dy) for t in ts if 0 <= t <= 1]


if __name__ == "__main__":
    print(segment_circle((-2, 0), (2, 0), (0, 0), 1))
    assert segment_circle((-2, 0), (2, 0), (0, 0), 1) == [(-1.0, 0.0), (1.0, 0.0)]
    assert segment_circle((-2, 5), (2, 5), (0, 0), 1) == []
    assert len(segment_circle((0, 0), (2, 0), (0, 0), 1)) == 1
