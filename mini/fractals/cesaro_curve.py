"""Cesaro curve: replace each segment by 4 with an inward-pointing 'spike' (angle 85 degrees)."""
import math


def refine(points, angle=math.radians(85)):
    out = [points[0]]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        side = L / (2 * (1 + math.cos(angle)))  # each arm length
        h = math.atan2(dy, dx)
        p1 = (x0 + side * math.cos(h), y0 + side * math.sin(h))
        p2 = (p1[0] + side * math.cos(h + angle), p1[1] + side * math.sin(h + angle))
        p3 = (p2[0] + side * math.cos(h), p2[1] + side * math.sin(h))
        out += [p1, p2, p3, (x1, y1)]
    return out


def render(points, w=60, h=22):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    grid = [[" "] * w for _ in range(h)]
    for (a, b), (c, d) in zip(points, points[1:]):
        for t in range(20):
            x, y = a + (c - a) * t / 19, b + (d - b) * t / 19
            gx = int((x - x0) / ((x1 - x0) or 1) * (w - 1))
            gy = int((y - y0) / ((y1 - y0) or 1) * (h - 1))
            grid[h - 1 - gy][gx] = "#"
    return "\n".join("".join(r) for r in grid)


if __name__ == "__main__":
    pts = [(0.0, 0.0), (1.0, 0.0)]
    for _ in range(3):
        pts = refine(pts)
    assert len(pts) == 4 ** 3 + 1
    assert abs(pts[-1][0] - 1) < 1e-9
    print(render(pts))
    print("ok")
