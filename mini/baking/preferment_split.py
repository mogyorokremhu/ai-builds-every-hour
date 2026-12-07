"""Split a recipe into a preferment (poolish/levain) and a final dough.

Usage: python preferment_split.py [flour_g] [prefermented_pct]
"""
import sys


def split(flour: float, pct: float, hydration: float = 1.0, final_hydration: float = 0.70):
    pre_flour = flour * pct
    pre_water = pre_flour * hydration
    total_water = flour * final_hydration
    return {
        "preferment flour": pre_flour,
        "preferment water": pre_water,
        "final flour": flour - pre_flour,
        "final water": total_water - pre_water,
    }


if __name__ == "__main__":
    flour = float(sys.argv[1]) if len(sys.argv) > 1 else 1000
    pct = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
    for k, v in split(flour, pct).items():
        print(f"{k:18s} {v:7.1f} g")
