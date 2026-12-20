"""Rough minimum glass thickness for a rectangular tank (rule-of-thumb hydrostatic estimate)."""
import math


def thickness_mm(length_cm: float, height_cm: float, safety: float = 3.8, modulus_mpa: float = 18.0) -> float:
    """Thickness for the front pane using t = h * sqrt(rho*g*h*L^2 / (2*sigma)) style scaling."""
    h = height_cm / 100
    span = length_cm / 100
    pressure = 1000 * 9.81 * h / 2  # mean Pa on the pane
    sigma = modulus_mpa * 1e6 / safety
    t = h * math.sqrt(pressure * (span / h) ** 0.5 / (2 * sigma)) * 4
    return round(t * 1000, 1)


if __name__ == "__main__":
    for l, h in [(60, 35), (100, 50), (150, 60)]:
        print(f"{l}x{h} cm: ~{thickness_mm(l, h)} mm")
