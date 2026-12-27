"""Optical libration in longitude of the Moon from its eccentric orbit (first-order)."""
import math

ECC = 0.0549


def libration_longitude_deg(mean_anomaly_deg: float) -> float:
    """Approximate: true minus mean anomaly (equation of centre) = how far the face rocks."""
    m = math.radians(mean_anomaly_deg)
    return math.degrees(2 * ECC * math.sin(m) + 1.25 * ECC ** 2 * math.sin(2 * m))


if __name__ == "__main__":
    peak = max(abs(libration_longitude_deg(m)) for m in range(360))
    assert 6.0 < peak < 7.0
    assert abs(libration_longitude_deg(0)) < 1e-9
    assert abs(libration_longitude_deg(180)) < 1e-9
    print(f"max longitude libration ~ {peak:.2f} deg")
    for m in range(0, 361, 45):
        print(f"M={m:3d}  {libration_longitude_deg(m):+.2f} deg")
