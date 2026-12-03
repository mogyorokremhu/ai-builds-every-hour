"""Fold a paper corner: angle bisector and angle trisection approximation (Abe's method is exact; here we compute the bisector fold)."""
import math


def bisector_direction(a_deg: float, b_deg: float) -> float:
    """Direction of the fold line that bisects two rays from a corner."""
    return (a_deg + b_deg) / 2


def reflect_point(p, angle_deg):
    """Reflect point p across the line through the origin at angle_deg."""
    t = math.radians(angle_deg)
    c, s = math.cos(2 * t), math.sin(2 * t)
    return (c * p[0] + s * p[1], s * p[0] - c * p[1])


if __name__ == "__main__":
    fold = bisector_direction(0, 60)
    print("bisector of 0 and 60 deg:", fold)
    x, y = reflect_point((1, 0), fold)
    print("edge point (1,0) folds to (%.3f, %.3f), angle %.1f" % (x, y, math.degrees(math.atan2(y, x))))
