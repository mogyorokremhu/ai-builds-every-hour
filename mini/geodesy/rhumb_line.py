"""Rhumb line (loxodrome) distance and constant bearing between two points."""
from math import radians, degrees, atan2, tan, log, cos, pi, sqrt

R_KM = 6371.0088


def rhumb(lat1: float, lon1: float, lat2: float, lon2: float) -> tuple[float, float]:
    """Return (distance_km, bearing_deg) along the rhumb line."""
    p1, p2 = radians(lat1), radians(lat2)
    dp = p2 - p1
    dl = radians(lon2 - lon1)
    if abs(dl) > pi:  # take the shorter way around
        dl = dl - 2 * pi if dl > 0 else dl + 2 * pi
    dpsi = log(tan(pi / 4 + p2 / 2) / tan(pi / 4 + p1 / 2))
    q = dp / dpsi if abs(dpsi) > 1e-12 else cos(p1)
    dist = sqrt(dp * dp + q * q * dl * dl) * R_KM
    brg = (degrees(atan2(dl, dpsi)) + 360) % 360
    return dist, brg


if __name__ == "__main__":
    d, b = rhumb(51.5074, -0.1278, 40.7128, -74.0060)
    print(f"London -> New York: {d:.0f} km at constant bearing {b:.1f} deg")
    d, b = rhumb(0, 0, 0, 90)
    assert abs(d - R_KM * pi / 2) < 1 and abs(b - 90) < 1e-6
    d, b = rhumb(10, 20, 50, 20)
    assert abs(b) < 1e-6 or abs(b - 360) < 1e-6
    print("self-checks passed")
