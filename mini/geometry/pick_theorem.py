"""Pick's theorem: A = I + B/2 - 1 for lattice polygons."""
from math import gcd


def area2(poly):
    """Twice the absolute shoelace area."""
    n = len(poly)
    return abs(sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)))


def boundary_points(poly):
    n = len(poly)
    return sum(gcd(abs(poly[i][0] - poly[(i + 1) % n][0]), abs(poly[i][1] - poly[(i + 1) % n][1])) for i in range(n))


def interior_points(poly):
    # 2A = 2I + B - 2  =>  I = (2A - B + 2) / 2
    return (area2(poly) - boundary_points(poly) + 2) // 2


if __name__ == "__main__":
    sq = [(0, 0), (4, 0), (4, 3), (0, 3)]
    tri = [(0, 0), (6, 0), (0, 4)]
    for name, p in (("rectangle", sq), ("triangle", tri)):
        print(name, "area", area2(p) / 2, "boundary", boundary_points(p), "interior", interior_points(p))
    assert interior_points(sq) == 6 and boundary_points(sq) == 14
    assert interior_points(tri) == 7
    print("ok")
