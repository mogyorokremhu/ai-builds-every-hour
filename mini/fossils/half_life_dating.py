"""Radiometric dating: age from parent/daughter ratio for common isotope systems."""
import math

HALF_LIVES_YEARS = {"C-14": 5730, "U-238": 4.468e9, "K-40": 1.248e9, "Rb-87": 4.88e10}


def age(isotope: str, daughter_per_parent: float) -> float:
    """Age in years: t = T_half / ln2 * ln(1 + D/P)."""
    return HALF_LIVES_YEARS[isotope] / math.log(2) * math.log(1 + daughter_per_parent)


def c14_age(fraction_remaining: float) -> float:
    return -HALF_LIVES_YEARS["C-14"] / math.log(2) * math.log(fraction_remaining)


if __name__ == "__main__":
    for iso, ratio in [("U-238", 0.05), ("K-40", 0.5), ("Rb-87", 0.02)]:
        print(f"{iso}: D/P={ratio} -> {age(iso, ratio):.3e} years")
    for f in (0.5, 0.25, 0.1, 0.01):
        print(f"C-14 {f:.0%} left -> {c14_age(f):,.0f} years")
