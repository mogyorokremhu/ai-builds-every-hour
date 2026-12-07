"""Thermal expansion of a bridge deck: dL = alpha * L * dT, with expansion joint sizing."""
from __future__ import annotations

ALPHA = {"steel": 12e-6, "concrete": 10e-6, "aluminium": 23e-6}


def expansion(material: str, length_m: float, d_temp: float) -> float:
    """Length change in mm."""
    return ALPHA[material] * length_m * d_temp * 1000


if __name__ == "__main__":
    for mat in ALPHA:
        e = expansion(mat, 100, 60)
        print(f"{mat:10s} 100 m deck, 60 K swing: {e:5.1f} mm -> joint gap >= {e * 1.25:5.1f} mm")
