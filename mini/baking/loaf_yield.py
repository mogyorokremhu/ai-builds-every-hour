"""How many loaves from a batch, accounting for bake loss (~12-15%).

Usage: python loaf_yield.py [dough_g] [loaf_g]
"""
import sys


def loaves(dough: float, baked_loaf: float, bake_loss: float = 0.13):
    raw_per_loaf = baked_loaf / (1 - bake_loss)
    n = int(dough // raw_per_loaf)
    return n, raw_per_loaf, dough - n * raw_per_loaf


if __name__ == "__main__":
    dough = float(sys.argv[1]) if len(sys.argv) > 1 else 3500
    loaf = float(sys.argv[2]) if len(sys.argv) > 2 else 750
    n, raw, left = loaves(dough, loaf)
    print(f"{n} loaves, scale {raw:.0f} g raw each, {left:.0f} g leftover")
