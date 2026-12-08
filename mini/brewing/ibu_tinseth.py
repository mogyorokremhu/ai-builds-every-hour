"""Hop bitterness (IBU) using Tinseth's formula.

Usage: python ibu_tinseth.py   (runs a sample IPA schedule)
"""
import math


def utilization(og: float, minutes: float) -> float:
    bigness = 1.65 * 0.000125 ** (og - 1)
    boil_time = (1 - math.exp(-0.04 * minutes)) / 4.15
    return bigness * boil_time


def ibu(grams: float, alpha_pct: float, minutes: float, og: float, litres: float) -> float:
    mg_per_l = grams * alpha_pct / 100 * 1000 / litres
    return mg_per_l * utilization(og, minutes)


def main() -> None:
    og, litres = 1.062, 20.0
    schedule = [("Magnum", 20, 14.0, 60), ("Cascade", 25, 5.5, 15), ("Citra", 30, 12.0, 5), ("Citra", 40, 12.0, 0)]
    total = 0.0
    for name, g, a, t in schedule:
        v = ibu(g, a, t, og, litres)
        total += v
        print(f"{name:8s} {g:3d} g  {a:4.1f}% AA  {t:2d} min -> {v:5.1f} IBU")
    print(f"Total: {total:.1f} IBU  (OG {og}, {litres} L)")


if __name__ == "__main__":
    main()
