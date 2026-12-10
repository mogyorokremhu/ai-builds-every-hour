"""Koch snowflake: perimeter/area growth and an ASCII render of the curve.

Usage: python koch_snowflake.py [depth]
"""
import math
import sys


def koch(depth: int):
    """Return the vertex list of the closed Koch snowflake (unit triangle side)."""
    pts = [(0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3) / 2)]
    pts = [pts[0], pts[2], pts[1]]  # clockwise so bumps point outward
    for _ in range(depth):
        new = []
        for i, (x1, y1) in enumerate(pts):
            x2, y2 = pts[(i + 1) % len(pts)]
            dx, dy = (x2 - x1) / 3, (y2 - y1) / 3
            a = (x1 + dx, y1 + dy)
            b = (x1 + 2 * dx, y1 + 2 * dy)
            c = (a[0] + dx * 0.5 + dy * math.sqrt(3) / 2, a[1] + dy * 0.5 - dx * math.sqrt(3) / 2)
            new += [(x1, y1), a, c, b]
        pts = new
    return pts


def stats(depth: int):
    """Closed forms: perimeter 3*(4/3)^n, area (2/5)*sqrt(3)... relative to the triangle."""
    perimeter = 3 * (4 / 3) ** depth
    tri = math.sqrt(3) / 4
    area = tri * (1 + sum(3 * 4 ** (k - 1) / 9 ** k for k in range(1, depth + 1)))
    return perimeter, area


def render(pts, w=72, h=34):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    grid = [[" "] * w for _ in range(h)]
    for i, (x1, y1) in enumerate(pts):
        x2, y2 = pts[(i + 1) % len(pts)]
        for t in range(25):
            f = t / 24
            x, y = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
            cx = int((x - min(xs)) / (max(xs) - min(xs)) * (w - 1))
            cy = int((max(ys) - y) / (max(ys) - min(ys)) * (h - 1))
            grid[cy][cx] = "*"
    return "\n".join("".join(r).rstrip() for r in grid)


if __name__ == "__main__":
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    pts = koch(d)
    p, a = stats(d)
    # check perimeter numerically
    num = sum(math.dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)))
    assert abs(num - p) < 1e-9
    print(render(pts))
    print(f"depth {d}: {len(pts)} vertices, perimeter {p:.4f}, area {a:.4f} (limit {math.sqrt(3)/4*1.6:.4f})")
