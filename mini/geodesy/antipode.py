"""Antipodal points and a test for whether two places are near-antipodes."""
from math import radians, sin, cos, asin, sqrt

R_KM = 6371.0088


def antipode(lat: float, lon: float) -> tuple[float, float]:
    """Point diametrically opposite on the globe."""
    return -lat, (lon + 180 + 180) % 360 - 180


def distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    p1, p2 = radians(a[0]), radians(b[0])
    h = sin((p2 - p1) / 2) ** 2 + cos(p1) * cos(p2) * sin(radians(b[1] - a[1]) / 2) ** 2
    return 2 * R_KM * asin(sqrt(h))


def near_antipodes(a: tuple[float, float], b: tuple[float, float], tol_km: float = 500) -> bool:
    return distance(a, antipode(*b)) <= tol_km


if __name__ == "__main__":
    print("Antipode of Budapest:", antipode(47.4979, 19.0402))
    assert antipode(10, 20) == (-10, -160)
    assert antipode(0, 180) == (0, 0)
    print("Madrid/Wellington near antipodes:", near_antipodes((40.42, -3.70), (-41.29, 174.78)))
    assert near_antipodes((40.42, -3.70), (-41.29, 174.78))
    print("self-checks passed")
