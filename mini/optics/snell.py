"""Snell's law refraction and critical angle."""
import math

INDEX = {"air": 1.0003, "water": 1.333, "glass": 1.52, "diamond": 2.417}


def refract(n1: float, n2: float, theta1_deg: float):
    """Return refracted angle in degrees, or None on total internal reflection."""
    s = n1 / n2 * math.sin(math.radians(theta1_deg))
    return None if abs(s) > 1 else math.degrees(math.asin(s))


def critical_angle(n1: float, n2: float):
    return math.degrees(math.asin(n2 / n1)) if n1 > n2 else None


if __name__ == "__main__":
    for a, b in (("air", "water"), ("water", "air"), ("glass", "air"), ("diamond", "air")):
        n1, n2 = INDEX[a], INDEX[b]
        res = [refract(n1, n2, t) for t in (20, 45, 60)]
        crit = critical_angle(n1, n2)
        print(f"{a}->{b}:", ["TIR" if r is None else round(r, 1) for r in res],
              "critical:", "none" if crit is None else round(crit, 1))
