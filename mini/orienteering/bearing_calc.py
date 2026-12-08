"""Compass bearings between map grid points, back-bearings and declination."""
import math


def bearing(x1: float, y1: float, x2: float, y2: float) -> float:
    """Grid bearing in degrees (0 = north/up, clockwise) from point 1 to point 2."""
    return math.degrees(math.atan2(x2 - x1, y2 - y1)) % 360


def back_bearing(b: float) -> float:
    return (b + 180) % 360


def to_magnetic(grid_bearing: float, declination_deg: float) -> float:
    """East declination is positive: magnetic = grid - declination."""
    return (grid_bearing - declination_deg) % 360


if __name__ == "__main__":
    b = bearing(0, 0, 300, 400)
    print(f"grid {b:.1f}, back {back_bearing(b):.1f}, magnetic (4E) {to_magnetic(b, 4):.1f}")
    assert round(bearing(0, 0, 0, 10)) == 0 and round(bearing(0, 0, -10, 0)) == 270
