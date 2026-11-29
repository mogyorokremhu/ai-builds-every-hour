"""Great-circle midpoint and centroid of several lat/lon points."""
from math import radians, degrees, sin, cos, atan2, sqrt


def midpoint(lat1: float, lon1: float, lat2: float, lon2: float) -> tuple[float, float]:
    """Midpoint along the great circle between two points."""
    p1, p2, l1, dl = radians(lat1), radians(lat2), radians(lon1), radians(lon2 - lon1)
    bx = cos(p2) * cos(dl)
    by = cos(p2) * sin(dl)
    lat = atan2(sin(p1) + sin(p2), sqrt((cos(p1) + bx) ** 2 + by ** 2))
    lon = l1 + atan2(by, cos(p1) + bx)
    return degrees(lat), (degrees(lon) + 540) % 360 - 180


def centroid(points: list[tuple[float, float]]) -> tuple[float, float]:
    """Geographic centre of points via the mean 3D unit vector."""
    x = y = z = 0.0
    for lat, lon in points:
        p, l = radians(lat), radians(lon)
        x += cos(p) * cos(l)
        y += cos(p) * sin(l)
        z += sin(p)
    n = len(points)
    x, y, z = x / n, y / n, z / n
    return degrees(atan2(z, sqrt(x * x + y * y))), degrees(atan2(y, x))


if __name__ == "__main__":
    print("London-Paris midpoint:", midpoint(51.5074, -0.1278, 48.8566, 2.3522))
    print("Centroid of 3 capitals:", centroid([(51.5, -0.12), (48.86, 2.35), (52.52, 13.4)]))
