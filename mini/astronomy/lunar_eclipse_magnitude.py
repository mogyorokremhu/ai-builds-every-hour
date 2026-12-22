"""Umbral magnitude of a lunar eclipse from the Moon's distance from shadow axis.

Uses mean radii: umbra radius at the Moon's distance ~ 0.7 deg-equivalent.
Run: python lunar_eclipse_magnitude.py
"""
import math

MOON_RADIUS_DEG = 0.259   # mean angular radius of the Moon
UMBRA_RADIUS_DEG = 0.70   # mean angular radius of Earth's umbra at the Moon


def umbral_magnitude(separation_deg: float) -> float:
    """Fraction of the Moon's diameter inside the umbra (can exceed 1; <0 = none)."""
    return (UMBRA_RADIUS_DEG + MOON_RADIUS_DEG - separation_deg) / (2 * MOON_RADIUS_DEG)


def classify(mag: float) -> str:
    if mag >= 1:
        return "total"
    if mag > 0:
        return "partial"
    return "penumbral or none"


if __name__ == "__main__":
    for sep in (0.0, 0.3, 0.44, 0.7, 0.95, 1.1):
        m = umbral_magnitude(sep)
        print(f"separation {sep:4.2f} deg -> magnitude {m:5.2f} ({classify(m)})")
