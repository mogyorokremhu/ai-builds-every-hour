"""Classify a breaking wave by the Iribarren number xi = slope / sqrt(H / L0)."""
from __future__ import annotations

import math


def breaker_type(beach_slope: float, wave_height_m: float, wavelength_m: float) -> str:
    """Return spilling, plunging, collapsing or surging."""
    xi = beach_slope / math.sqrt(wave_height_m / wavelength_m)
    if xi < 0.5:
        return "spilling"
    if xi < 3.3:
        return "plunging"
    if xi < 5.0:
        return "collapsing"
    return "surging"


if __name__ == "__main__":
    for slope in (0.01, 0.05, 0.1, 0.3):
        print(f"slope {slope:<5} -> {breaker_type(slope, 1.5, 140)}")
