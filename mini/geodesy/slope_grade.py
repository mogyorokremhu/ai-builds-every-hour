"""Slope, grade and bearing of a path from elevation samples."""
from math import atan, degrees, hypot


def grade_percent(rise: float, run: float) -> float:
    return 100 * rise / run


def slope_degrees(rise: float, run: float) -> float:
    return degrees(atan(rise / run))


def profile(points: list[tuple[float, float]]) -> list[dict]:
    """points are (distance_m, elevation_m); returns per-segment stats."""
    out = []
    for (d1, z1), (d2, z2) in zip(points, points[1:]):
        run, rise = d2 - d1, z2 - z1
        out.append({"run": run, "rise": rise, "grade": grade_percent(rise, run),
                    "slope": slope_degrees(rise, run), "length": hypot(run, rise)})
    return out


def total_climb(points: list[tuple[float, float]]) -> tuple[float, float]:
    """(ascent, descent) in metres."""
    up = sum(max(0, b[1] - a[1]) for a, b in zip(points, points[1:]))
    down = sum(max(0, a[1] - b[1]) for a, b in zip(points, points[1:]))
    return up, down


if __name__ == "__main__":
    pts = [(0, 100), (500, 130), (1000, 120), (1500, 160)]
    for seg in profile(pts):
        print(f"{seg['grade']:+.1f}% ({seg['slope']:+.2f} deg) over {seg['run']:.0f} m")
    assert total_climb(pts) == (70, 10)
    assert abs(grade_percent(3, 100) - 3) < 1e-9
    assert abs(slope_degrees(1, 1) - 45) < 1e-9
    print("self-checks passed")
