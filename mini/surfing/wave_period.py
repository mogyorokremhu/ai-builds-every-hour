"""Deep-water wave speed and length from swell period."""
from __future__ import annotations

import math

G = 9.81


def wavelength_m(period_s: float) -> float:
    """Deep-water wavelength L = g T^2 / (2 pi)."""
    return G * period_s ** 2 / (2 * math.pi)


def speed_kmh(period_s: float) -> float:
    """Phase speed c = L / T, in km/h."""
    return wavelength_m(period_s) / period_s * 3.6


if __name__ == "__main__":
    for t in (6, 9, 12, 15, 18):
        print(f"{t:>2}s swell: {wavelength_m(t):6.0f} m long, {speed_kmh(t):5.1f} km/h")
