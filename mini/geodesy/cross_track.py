"""Cross-track distance of a point from a great-circle path, and along-track distance."""
from math import radians, sin, cos, asin, atan2, acos, sqrt

R_KM = 6371.0088


def _ang(lat1, lon1, lat2, lon2):
    p1, p2, dl = radians(lat1), radians(lat2), radians(lon2 - lon1)
    a = sin((p2 - p1) / 2) ** 2 + cos(p1) * cos(p2) * sin(dl / 2) ** 2
    return 2 * asin(sqrt(a))


def _brg(lat1, lon1, lat2, lon2):
    p1, p2, dl = radians(lat1), radians(lat2), radians(lon2 - lon1)
    return atan2(sin(dl) * cos(p2), cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl))


def cross_track(start, end, point) -> float:
    """Signed km distance of point from the start->end path (negative = left)."""
    d13 = _ang(*start, *point)
    t13, t12 = _brg(*start, *point), _brg(*start, *end)
    return asin(sin(d13) * sin(t13 - t12)) * R_KM


def along_track(start, end, point) -> float:
    """Km along the path from start to the point closest to `point`."""
    d13 = _ang(*start, *point)
    xt = cross_track(start, end, point) / R_KM
    return acos(max(-1.0, min(1.0, cos(d13) / cos(xt)))) * R_KM


if __name__ == "__main__":
    a, b, p = (51.5, -0.12), (48.86, 2.35), (50.0, 2.0)
    print(f"cross-track: {cross_track(a, b, p):.1f} km, along-track: {along_track(a, b, p):.1f} km")
