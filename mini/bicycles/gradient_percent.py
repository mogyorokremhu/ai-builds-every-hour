"""Gradient maths: percent grade, angle, and the climb for a given distance."""
from math import atan, degrees, hypot, tan, radians


def grade_percent(rise, run):
    """Percent grade from rise and horizontal run (same unit)."""
    return 100 * rise / run


def grade_angle(percent):
    """Slope angle in degrees for a percent grade."""
    return degrees(atan(percent / 100))


def climb(distance_along_road, percent):
    """(rise, run) for a distance measured along the road surface."""
    a = atan(percent / 100)
    return distance_along_road * hypot(0, 1) * (tan(a) / hypot(1, tan(a))), distance_along_road / hypot(1, tan(a))


if __name__ == "__main__":
    for g in (3, 8, 12, 20):
        rise, run = climb(1000, g)
        print(f"{g:2d}% = {grade_angle(g):4.1f} deg; 1 km of road climbs {rise:5.1f} m over {run:6.1f} m")
    rise, run = climb(1000, 10)
    assert abs(grade_percent(rise, run) - 10) < 1e-9
