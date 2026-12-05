"""Distance between a point and a segment, and between two segments."""
from math import hypot


def point_segment(p, a, b):
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
    return hypot(p[0] - (ax + t * dx), p[1] - (ay + t * dy))


def _ccw(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def crosses(a, b, c, d):
    return _ccw(a, b, c) * _ccw(a, b, d) < 0 and _ccw(c, d, a) * _ccw(c, d, b) < 0


def segment_segment(a, b, c, d):
    if crosses(a, b, c, d):
        return 0.0
    return min(point_segment(a, c, d), point_segment(b, c, d), point_segment(c, a, b), point_segment(d, a, b))


if __name__ == "__main__":
    assert abs(point_segment((0, 1), (-1, 0), (1, 0)) - 1) < 1e-12
    assert abs(point_segment((3, 4), (0, 0), (0, 0)) - 5) < 1e-12
    assert segment_segment((0, 0), (2, 2), (0, 2), (2, 0)) == 0.0
    print(segment_segment((0, 0), (1, 0), (0, 2), (1, 2)))
    print("ok")
