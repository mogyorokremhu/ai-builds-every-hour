"""Ritter-style bounding sphere for a point cloud, plus a ray quick-reject test."""
from __future__ import annotations
import math


def dist(a, b):
    return math.dist(a, b)


def bounding_sphere(points):
    """Approximate smallest enclosing sphere (center, radius); always contains every point."""
    p0 = points[0]
    a = max(points, key=lambda p: dist(p, p0))
    b = max(points, key=lambda p: dist(p, a))
    c = tuple((a[i] + b[i]) / 2 for i in range(3))
    r = dist(a, b) / 2
    for p in points:
        d = dist(p, c)
        if d > r:
            r = (r + d) / 2
            k = (d - r) / d
            c = tuple(c[i] + (p[i] - c[i]) * k for i in range(3))
    return c, r


def ray_misses(origin, direction, center, radius) -> bool:
    """Cheap test: True when the ray cannot touch the sphere."""
    oc = [center[i] - origin[i] for i in range(3)]
    t = sum(oc[i] * direction[i] for i in range(3))
    closest2 = sum(v * v for v in oc) - t * t
    return closest2 > radius * radius and t > 0 or (t < 0 and sum(v * v for v in oc) > radius * radius)


if __name__ == "__main__":
    import random
    random.seed(4)
    pts = [tuple(random.uniform(-3, 3) for _ in range(3)) for _ in range(200)]
    c, r = bounding_sphere(pts)
    assert all(dist(p, c) <= r + 1e-9 for p in pts)
    print("center", tuple(round(v, 2) for v in c), "radius", round(r, 3))
    assert ray_misses((10, 10, 0), (0, 0, 1), c, r)
    assert not ray_misses((0, 0, -10), (0, 0, 1), c, r)
    print("ok")
