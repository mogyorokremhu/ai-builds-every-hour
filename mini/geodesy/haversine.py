"""Great-circle distance, bearing and destination point on a sphere."""
from math import radians, degrees, sin, cos, asin, atan2, sqrt

R_KM = 6371.0088


def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Distance in km between two lat/lon points."""
    p1, p2 = radians(lat1), radians(lat2)
    dp, dl = p2 - p1, radians(lon2 - lon1)
    a = sin(dp / 2) ** 2 + cos(p1) * cos(p2) * sin(dl / 2) ** 2
    return 2 * R_KM * asin(sqrt(a))


def bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Initial bearing in degrees (0 = north, clockwise)."""
    p1, p2, dl = radians(lat1), radians(lat2), radians(lon2 - lon1)
    y = sin(dl) * cos(p2)
    x = cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl)
    return (degrees(atan2(y, x)) + 360) % 360


def destination(lat: float, lon: float, brg: float, km: float) -> tuple[float, float]:
    """Point reached travelling km along an initial bearing."""
    d, b, p1, l1 = km / R_KM, radians(brg), radians(lat), radians(lon)
    p2 = asin(sin(p1) * cos(d) + cos(p1) * sin(d) * cos(b))
    l2 = l1 + atan2(sin(b) * sin(d) * cos(p1), cos(d) - sin(p1) * sin(p2))
    return degrees(p2), (degrees(l2) + 540) % 360 - 180


if __name__ == "__main__":
    bp, lon = (47.4979, 19.0402), (51.5074, -0.1278)
    print(f"Budapest -> London: {haversine(*bp, *lon):.0f} km, bearing {bearing(*bp, *lon):.1f} deg")
    lat, lo = destination(*bp, 90, 100)
    print(f"100 km due east of Budapest: {lat:.4f}, {lo:.4f}")
