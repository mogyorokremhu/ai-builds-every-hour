"""Reflect and rotate points: across a line, about a centre."""
from math import cos, sin, radians


def rotate(p, deg, c=(0.0, 0.0)):
    t = radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * cos(t) - y * sin(t), c[1] + x * sin(t) + y * cos(t))


def reflect(p, a, b):
    """Reflect p across the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = a[0] + t * dx, a[1] + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])


if __name__ == "__main__":
    r = rotate((1, 0), 90)
    assert abs(r[0]) < 1e-9 and abs(r[1] - 1) < 1e-9
    assert reflect((2, 1), (0, 0), (1, 0)) == (2, -1)
    assert all(abs(u - v) < 1e-9 for u, v in zip(reflect((3, 4), (0, 0), (1, 1)), (4, 3)))
    print("ok")
