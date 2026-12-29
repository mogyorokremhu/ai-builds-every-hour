"""Area of a map polygon (shoelace) on a flat grid, plus its centroid and perimeter."""
import math

def area(pts: list[tuple[float, float]]) -> float:
    s = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def perimeter(pts: list[tuple[float, float]]) -> float:
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))

def centroid(pts: list[tuple[float, float]]) -> tuple[float, float]:
    a = 0.0
    cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        c = x1 * y2 - x2 * y1
        a += c
        cx += (x1 + x2) * c
        cy += (y1 + y2) * c
    a /= 2
    return cx / (6 * a), cy / (6 * a)

if __name__ == "__main__":
    plot = [(0, 0), (40, 0), (40, 25), (10, 30), (0, 20)]
    print(f"area {area(plot):.1f} m2, perimeter {perimeter(plot):.1f} m")
    print("centroid (%.2f, %.2f)" % centroid(plot))
