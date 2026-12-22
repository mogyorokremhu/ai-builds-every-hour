"""Dawes limit and Rayleigh criterion for a telescope aperture.

Run: python resolving_power.py [aperture_mm]
"""
import math
import sys


def dawes_arcsec(aperture_mm: float) -> float:
    return 116.0 / aperture_mm


def rayleigh_arcsec(aperture_mm: float, wavelength_nm: float = 550.0) -> float:
    rad = 1.22 * wavelength_nm * 1e-9 / (aperture_mm * 1e-3)
    return math.degrees(rad) * 3600


def limiting_magnitude(aperture_mm: float) -> float:
    """Rule-of-thumb visual limit under dark skies."""
    return 7.5 + 5 * math.log10(aperture_mm / 10)


if __name__ == "__main__":
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 150
    print(f"{a:.0f} mm: Dawes {dawes_arcsec(a):.2f}\"  Rayleigh {rayleigh_arcsec(a):.2f}\"  "
          f"limiting mag {limiting_magnitude(a):.1f}")
