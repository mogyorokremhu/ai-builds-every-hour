"""Area of a polygon on a sphere (spherical excess) and perimeter."""
from math import radians, sin, tan, atan2, sqrt, cos, asin

R_KM = 6371.0088


def _hav(a, b, c, d):
    p1, p2 = radians(a), radians(c)
    h = sin((p2 - p1) / 2) ** 2 + cos(p1) * cos(p2) * sin(radians(d - b) / 2) ** 2
    return 2 * R_KM * asin(sqrt(h))


def polygon_area_km2(points: list[tuple[float, float]]) -> float:
    """Area in km^2 of a small/medium (lat, lon) polygon, using the
    Chamberlain-Duquette approximation."""
    n = len(points)
    total = 0.0
    for i in range(n):
        lat1, lon1 = points[i]
        lat2, lon2 = points[(i + 1) % n]
        total += radians(lon2 - lon1) * (2 + sin(radians(lat1)) + sin(radians(lat2)))
    return abs(total) * R_KM ** 2 / 2


def perimeter_km(points: list[tuple[float, float]]) -> float:
    n = len(points)
    return sum(_hav(*points[i], *points[(i + 1) % n]) for i in range(n))


if __name__ == "__main__":
    # A 1 x 1 degree box at the equator is about 12,364 km^2.
    box = [(0, 0), (0, 1), (1, 1), (1, 0)]
    a = polygon_area_km2(box)
    print(f"1x1 deg box: {a:.0f} km2, perimeter {perimeter_km(box):.1f} km")
    assert abs(a - 12364) < 60
    colorado = [(41, -109.05), (41, -102.05), (37, -102.05), (37, -109.05)]
    print(f"Colorado approx: {polygon_area_km2(colorado):.0f} km2 (real ~269,837)")
