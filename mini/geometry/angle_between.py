"""Angles between vectors and turn direction."""
from math import acos, atan2, degrees, hypot


def angle(u, v):
    """Unsigned angle in degrees between two vectors."""
    d = (u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v))
    return degrees(acos(max(-1.0, min(1.0, d))))


def signed_angle(u, v):
    """Signed angle in degrees from u to v (counter-clockwise positive)."""
    return degrees(atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]))


def turn(a, b, c):
    """'left', 'right' or 'straight' for the path a->b->c."""
    cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
    return "left" if cr > 0 else "right" if cr < 0 else "straight"


if __name__ == "__main__":
    assert round(angle((1, 0), (0, 1))) == 90
    assert round(signed_angle((0, 1), (1, 0))) == -90
    assert turn((0, 0), (1, 0), (1, 1)) == "left" and turn((0, 0), (1, 0), (2, 0)) == "straight"
    print("ok")
