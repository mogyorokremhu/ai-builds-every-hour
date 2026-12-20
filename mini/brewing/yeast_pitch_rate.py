"""Yeast cells needed for a healthy pitch.

Usage: python yeast_pitch_rate.py LITRES PLATO [lager]
"""
import sys


def plato_from_sg(sg: float) -> float:
    """Convert specific gravity to degrees Plato."""
    return -616.868 + 1111.14 * sg - 630.272 * sg**2 + 135.997 * sg**3


def cells_needed(litres: float, plato: float, lager: bool = False) -> float:
    """Billions of cells: 0.75 (ale) or 1.5 (lager) million per mL per degree Plato."""
    rate = 1.5 if lager else 0.75
    return rate * litres * 1000 * plato / 1000


def packs(cells_billion: float, per_pack: float = 100.0) -> int:
    """Whole packs of dry/liquid yeast at ~100 billion cells each."""
    return max(1, -(-int(cells_billion) // int(per_pack)))


if __name__ == "__main__":
    l, p = float(sys.argv[1]), float(sys.argv[2])
    lager = len(sys.argv) > 3 and sys.argv[3] == "lager"
    c = cells_needed(l, p, lager)
    print(f"{c:.0f} billion cells -> {packs(c)} pack(s)")
