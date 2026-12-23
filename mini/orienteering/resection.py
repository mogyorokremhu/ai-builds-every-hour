"""Resection: find your position from back-bearings to two known landmarks."""
import math


def resect(p1: tuple[float, float], b1: float, p2: tuple[float, float], b2: float) -> tuple[float, float]:
    """Position from grid bearings (degrees, 0=north, clockwise) *measured from you to* landmarks p1, p2."""
    d1 = (math.sin(math.radians(b1)), math.cos(math.radians(b1)))
    d2 = (math.sin(math.radians(b2)), math.cos(math.radians(b2)))
    det = d1[0] * -d2[1] - d1[1] * -d2[0]
    if abs(det) < 1e-9:
        raise ValueError("bearings are parallel; pick landmarks at a wider angle")
    rx, ry = p1[0] - p2[0], p1[1] - p2[1]
    t = (rx * -d2[1] - ry * -d2[0]) / det
    return p1[0] - t * d1[0], p1[1] - t * d1[1]


if __name__ == "__main__":
    # standing at (100, 100): tower at (100, 400) is due north, hut at (400, 100) due east
    x, y = resect((100, 400), 0, (400, 100), 90)
    print(f"position ({x:.1f}, {y:.1f})")
    assert round(x) == 100 and round(y) == 100
