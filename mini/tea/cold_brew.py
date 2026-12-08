"""Cold-brew planner: steeping hours by tea type and a leaf-per-litre suggestion.

Usage: python cold_brew.py
"""
HOURS = {"green": (6, 8), "black": (8, 12), "oolong": (6, 10), "white": (8, 12), "herbal": (4, 8)}


def plan(kind: str, litres: float = 1.0) -> str:
    lo, hi = HOURS[kind]
    grams = round(8 * litres, 1)  # ~8 g leaf per litre, cold brew needs a bit more than hot
    return f"{kind}: {grams} g in {litres} L, fridge {lo}-{hi} h, strain, drink within 48 h"


if __name__ == "__main__":
    for k in HOURS:
        print(plan(k, 1.5))
