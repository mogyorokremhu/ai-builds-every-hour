"""Chloride-to-sulfate ratio guide for brewing water.

Usage: python water_chloride_sulfate.py CHLORIDE_PPM SULFATE_PPM
"""
import sys


def ratio(sulfate: float, chloride: float) -> float:
    """Sulfate:chloride ratio (higher means a crisper, hoppier beer)."""
    return sulfate / chloride if chloride else float("inf")


def profile(sulfate: float, chloride: float) -> str:
    """Describe the flavour balance implied by the ratio."""
    r = ratio(sulfate, chloride)
    if r < 0.5:
        return "very malty"
    if r < 0.8:
        return "malty"
    if r <= 1.5:
        return "balanced"
    if r <= 4:
        return "bitter / hoppy"
    return "very bitter"


if __name__ == "__main__":
    cl, so4 = float(sys.argv[1]), float(sys.argv[2])
    print(f"SO4:Cl = {ratio(so4, cl):.2f} -> {profile(so4, cl)}")
