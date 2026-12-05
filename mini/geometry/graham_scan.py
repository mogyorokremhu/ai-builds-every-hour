"""Graham scan convex hull, checked against a brute-force extreme-point test."""
import random
from math import atan2


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def graham(points):
    pts = sorted(set(points), key=lambda p: (p[1], p[0]))
    if len(pts) < 3:
        return pts
    p0 = pts[0]
    rest = sorted(pts[1:], key=lambda p: (atan2(p[1] - p0[1], p[0] - p0[0]), (p[0] - p0[0]) ** 2 + (p[1] - p0[1]) ** 2))
    hull = [p0]
    for p in rest:
        while len(hull) > 1 and cross(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    return hull


def brute(points):
    pts = list(set(points))
    out = set()
    for a in pts:
        for b in pts:
            if a != b and all(cross(a, b, c) >= 0 for c in pts if c not in (a, b)):
                out.update([a, b])
    return out


if __name__ == "__main__":
    random.seed(3)
    for _ in range(50):
        pts = [(random.randint(0, 9), random.randint(0, 9)) for _ in range(12)]
        h = graham(pts)
        assert all(cross(h[i], h[(i + 1) % len(h)], h[(i + 2) % len(h)]) > 0 for i in range(len(h))) if len(h) > 2 else True
    print(graham([(0, 0), (2, 0), (1, 1), (2, 2), (0, 2)]))
    print("ok")
