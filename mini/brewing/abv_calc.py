"""Beer ABV and attenuation from original and final gravity.

Usage: python abv_calc.py 1.055 1.012
"""
import sys


def abv(og: float, fg: float) -> float:
    """Alcohol by volume (%), standard (OG-FG)*131.25 formula."""
    return (og - fg) * 131.25


def abv_advanced(og: float, fg: float) -> float:
    """Higher-accuracy formula for strong beers."""
    return (76.08 * (og - fg) / (1.775 - og)) * (fg / 0.794)


def attenuation(og: float, fg: float) -> float:
    """Apparent attenuation, percent of sugars fermented."""
    return (og - fg) / (og - 1) * 100


def main(argv: list[str]) -> None:
    og, fg = (float(argv[1]), float(argv[2])) if len(argv) > 2 else (1.055, 1.012)
    print(f"OG {og:.3f}  FG {fg:.3f}")
    print(f"ABV (simple)   : {abv(og, fg):.2f}%")
    print(f"ABV (advanced) : {abv_advanced(og, fg):.2f}%")
    print(f"Attenuation    : {attenuation(og, fg):.1f}%")


if __name__ == "__main__":
    main(sys.argv)
