"""Fundamental vertical frequency of a simply supported bridge girder, with a footfall resonance check."""
from __future__ import annotations
import math


def frequency(e: float, i: float, mass_per_m: float, length: float) -> float:
    """f1 = (pi / 2L^2) * sqrt(EI / m), in Hz (E Pa, I m^4, m kg/m, L m)."""
    return math.pi / (2 * length ** 2) * math.sqrt(e * i / mass_per_m)


def walking_risk(f: float) -> str:
    """Pedestrian pacing is ~1.6-2.4 Hz; the second harmonic reaches 3.5-4.8 Hz."""
    if 1.6 <= f <= 2.4 or 3.5 <= f <= 4.8:
        return "RISK: in pedestrian resonance band"
    return "ok"


if __name__ == "__main__":
    for L in (20, 30, 40, 60, 80):
        f = frequency(200e9, 0.05, 1500, L)
        print(f"L={L:3d} m  f1={f:5.2f} Hz  {walking_risk(f)}")
