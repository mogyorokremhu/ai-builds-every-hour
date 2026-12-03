"""Centroid and signed area of a simple polygon (shoelace formula)."""
from __future__ import annotations


def area_centroid(pts: list[tuple[float, float]]) -> tuple[float, tuple[float, float]]:
    """Return (signed area, centroid). Positive area means counter-clockwise."""
    a = cx = cy = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        a += cr
        cx += (x0 + x1) * cr
        cy += (y0 + y1) * cr
    a /= 2
    if a == 0:
        raise ValueError("degenerate polygon")
    return a, (cx / (6 * a), cy / (6 * a))


if __name__ == "__main__":
    a, c = area_centroid([(0, 0), (4, 0), (4, 3), (0, 3)])
    print(f"area={a} centroid={c}")
    assert a == 12 and c == (2.0, 1.5)
    a, c = area_centroid([(0, 0), (0, 3), (4, 0)])
    print(f"area={a} centroid={c}")
    assert a == -6
