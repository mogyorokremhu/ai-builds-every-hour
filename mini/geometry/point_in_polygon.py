"""Point-in-polygon tests: ray casting and winding number."""
from __future__ import annotations


def ray_cast(pt, poly) -> bool:
    x, y = pt
    inside = False
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            inside = not inside
    return inside


def winding(pt, poly) -> int:
    x, y = pt
    w = 0
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        cross = (x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)
        if y0 <= y < y1 and cross > 0:
            w += 1
        elif y1 <= y < y0 and cross < 0:
            w -= 1
    return w


if __name__ == "__main__":
    sq = [(0, 0), (4, 0), (4, 4), (0, 4)]
    assert ray_cast((2, 2), sq) and not ray_cast((5, 2), sq)
    assert winding((2, 2), sq) == 1 and winding((5, 2), sq) == 0
    print("point_in_polygon ok")
