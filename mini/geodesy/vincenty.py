"""Vincenty's inverse formula: geodesic distance on the WGS-84 ellipsoid."""
from math import radians, sin, cos, tan, atan, atan2, sqrt

A = 6378137.0
F = 1 / 298.257223563
B = (1 - F) * A


def vincenty(p1: tuple[float, float], p2: tuple[float, float], iters: int = 200) -> float:
    """Distance in metres between (lat, lon) points; raises on non-convergence."""
    if p1 == p2:
        return 0.0
    L = radians(p2[1] - p1[1])
    U1 = atan((1 - F) * tan(radians(p1[0])))
    U2 = atan((1 - F) * tan(radians(p2[0])))
    sU1, cU1, sU2, cU2 = sin(U1), cos(U1), sin(U2), cos(U2)
    lam = L
    for _ in range(iters):
        sl, cl = sin(lam), cos(lam)
        ss = sqrt((cU2 * sl) ** 2 + (cU1 * sU2 - sU1 * cU2 * cl) ** 2)
        if ss == 0:
            return 0.0
        cs = sU1 * sU2 + cU1 * cU2 * cl
        sigma = atan2(ss, cs)
        sa = cU1 * cU2 * sl / ss
        c2a = 1 - sa * sa
        c2sm = cs - 2 * sU1 * sU2 / c2a if c2a else 0.0
        C = F / 16 * c2a * (4 + F * (4 - 3 * c2a))
        new = L + (1 - C) * F * sa * (sigma + C * ss * (c2sm + C * cs * (-1 + 2 * c2sm ** 2)))
        if abs(new - lam) < 1e-12:
            lam = new
            break
        lam = new
    else:
        raise ValueError("Vincenty failed to converge (near-antipodal points)")
    u2 = c2a * (A * A - B * B) / (B * B)
    k1 = (sqrt(1 + u2) - 1) / (sqrt(1 + u2) + 1)
    a1 = (1 + k1 * k1 / 4) / (1 - k1)
    b1 = k1 * (1 - 3 * k1 * k1 / 8)
    ds = b1 * ss * (c2sm + b1 / 4 * (cs * (-1 + 2 * c2sm ** 2) - b1 / 6 * c2sm * (-3 + 4 * ss ** 2) * (-3 + 4 * c2sm ** 2)))
    return B * a1 * (sigma - ds)


if __name__ == "__main__":
    d = vincenty((47.4979, 19.0402), (48.2082, 16.3738))
    print(f"Budapest-Vienna: {d / 1000:.3f} km")
    assert 210_000 < d < 220_000
    # Flinders Peak to Buninyong (Vincenty's own test): 54972.271 m
    assert abs(vincenty((-37.95103341, 144.42486788), (-37.65282113, 143.92649552)) - 54972.271) < 0.01
    print("self-checks passed")
