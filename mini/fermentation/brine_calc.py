"""Salt needed for a fermentation brine (vegetables, kimchi, pickles).

Usage: python brine_calc.py [water_grams] [percent]
"""
import sys


def brine_salt(water_g: float, percent: float) -> float:
    """Grams of salt for a brine of ``percent`` % salt by total weight (salt + water)."""
    if not 0 < percent < 100:
        raise ValueError("percent must be between 0 and 100")
    return water_g * percent / (100 - percent)


def dry_salt(veg_g: float, percent: float = 2.0) -> float:
    """Dry-salting (sauerkraut): salt as a % of vegetable weight."""
    return veg_g * percent / 100


if __name__ == "__main__":
    water = float(sys.argv[1]) if len(sys.argv) > 1 else 1000.0
    pct = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
    print(f"{water:g} g water at {pct:g}% brine needs {brine_salt(water, pct):.1f} g salt")
    print(f"Sauerkraut, 1000 g cabbage at 2%: {dry_salt(1000):.0f} g salt")
