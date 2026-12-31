"""Simple model of a windsock's sag: gravity vs drag."""
import math


def sag_angle(knots: float, weight_n: float = 0.4, drag_per_kt2: float = 0.0012) -> float:
    """Angle (deg) the sock hangs below horizontal."""
    drag = drag_per_kt2 * knots ** 2
    return math.degrees(math.atan2(weight_n, drag)) if drag else 90.0


if __name__ == "__main__":
    for k in (2, 5, 10, 15, 25):
        print(k, "kt ->", round(sag_angle(k), 1), "deg below horizontal")
