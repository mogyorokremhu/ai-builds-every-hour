"""Lattice geometry: points on segments, visible lattice points and Farey-style counts."""
from math import gcd


def points_on_segment(a, b):
    """Lattice points on the closed segment a-b (gcd of the deltas + 1)."""
    return gcd(abs(b[0] - a[0]), abs(b[1] - a[1])) + 1


def visible_from_origin(n):
    """Count lattice points (x, y), 1<=x,y<=n, visible from the origin (gcd == 1)."""
    return sum(1 for x in range(1, n + 1) for y in range(1, n + 1) if gcd(x, y) == 1)


def lattice_points_in_circle(r2):
    """Count lattice points with x^2 + y^2 <= r2 (Gauss circle problem)."""
    r = int(r2 ** 0.5)
    return sum(1 for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= r2)


if __name__ == "__main__":
    assert points_on_segment((0, 0), (6, 4)) == 3
    assert visible_from_origin(2) == 3
    assert lattice_points_in_circle(25) == 81
    print("ok", visible_from_origin(10), lattice_points_in_circle(100))
