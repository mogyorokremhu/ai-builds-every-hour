"""Ray intersection primitives (sphere, plane, triangle) with built-in self-checks."""
from __future__ import annotations
import math

Vec = tuple[float, float, float]


def sub(a: Vec, b: Vec) -> Vec: return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def add(a: Vec, b: Vec) -> Vec: return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def mul(a: Vec, k: float) -> Vec: return (a[0]*k, a[1]*k, a[2]*k)
def dot(a: Vec, b: Vec) -> float: return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a: Vec, b: Vec) -> Vec:
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a: Vec) -> Vec:
    n = math.sqrt(dot(a, a))
    return (a[0]/n, a[1]/n, a[2]/n)


def hit_sphere(o: Vec, d: Vec, c: Vec, r: float) -> float | None:
    """Nearest positive t where o + t*d hits the sphere, or None (d normalized)."""
    oc = sub(o, c)
    b = dot(oc, d)
    disc = b*b - (dot(oc, oc) - r*r)
    if disc < 0:
        return None
    s = math.sqrt(disc)
    for t in (-b - s, -b + s):
        if t > 1e-6:
            return t
    return None


def hit_plane(o: Vec, d: Vec, p: Vec, n: Vec) -> float | None:
    """Hit a plane through p with normal n."""
    den = dot(n, d)
    if abs(den) < 1e-9:
        return None
    t = dot(n, sub(p, o)) / den
    return t if t > 1e-6 else None


def hit_triangle(o: Vec, d: Vec, a: Vec, b: Vec, c: Vec) -> float | None:
    """Moller-Trumbore ray/triangle intersection."""
    e1, e2 = sub(b, a), sub(c, a)
    h = cross(d, e2)
    det = dot(e1, h)
    if abs(det) < 1e-9:
        return None
    f = 1.0 / det
    s = sub(o, a)
    u = f * dot(s, h)
    if u < 0 or u > 1:
        return None
    q = cross(s, e1)
    v = f * dot(d, q)
    if v < 0 or u + v > 1:
        return None
    t = f * dot(e2, q)
    return t if t > 1e-6 else None


if __name__ == "__main__":
    z = (0.0, 0.0, 1.0)
    assert abs(hit_sphere((0, 0, 0), z, (0, 0, 5), 1) - 4) < 1e-9
    assert hit_sphere((0, 0, 0), z, (0, 3, 5), 1) is None
    assert hit_sphere((0, 0, 0), z, (0, 0, -5), 1) is None
    assert abs(hit_plane((0, 0, 0), z, (0, 0, 7), z) - 7) < 1e-9
    assert hit_plane((0, 0, 0), (1.0, 0, 0), (0, 0, 7), z) is None
    tri = ((-1, -1, 3), (1, -1, 3), (0, 1, 3))
    assert abs(hit_triangle((0, 0, 0), z, *tri) - 3) < 1e-9
    assert hit_triangle((5, 0, 0), z, *tri) is None
    print("ray_math self-checks passed")
