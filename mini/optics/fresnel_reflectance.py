"""Fresnel reflectance of a flat interface for s and p polarisation, and Brewster's angle."""
import math


def reflectance(theta_deg: float, n1: float = 1.0, n2: float = 1.5) -> tuple[float, float]:
    """Return (Rs, Rp) for light going from n1 into n2."""
    ti = math.radians(theta_deg)
    s = n1 * math.sin(ti) / n2
    if s >= 1:
        return 1.0, 1.0
    tt = math.asin(s)
    ci, ct = math.cos(ti), math.cos(tt)
    rs = ((n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)) ** 2
    rp = ((n1 * ct - n2 * ci) / (n1 * ct + n2 * ci)) ** 2
    return rs, rp


def brewster(n1: float, n2: float) -> float:
    return math.degrees(math.atan(n2 / n1))


if __name__ == "__main__":
    print(f"Brewster angle air->glass: {brewster(1, 1.5):.2f} deg")
    for a in range(0, 90, 10):
        rs, rp = reflectance(a)
        print(f"{a:2d} deg  Rs={rs:.3f}  Rp={rp:.3f}")
