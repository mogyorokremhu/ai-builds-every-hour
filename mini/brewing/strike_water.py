"""Mash strike-water temperature and volume.

Usage: python strike_water.py [grain_kg] [target_C] [grain_C] [ratio_L_per_kg]
"""
import sys


def strike_temp(target_c: float, grain_c: float, ratio: float) -> float:
    """Strike temperature (C) for a water:grain ratio in L/kg (metric Palmer formula)."""
    return (0.41 / ratio) * (target_c - grain_c) + target_c


def strike_volume(grain_kg: float, ratio: float) -> float:
    return grain_kg * ratio


def main(argv: list[str]) -> None:
    a = [float(x) for x in argv[1:]] + [5.0, 67.0, 20.0, 2.6][len(argv) - 1:]
    kg, target, grain, ratio = a[:4]
    print(f"Grain {kg} kg, mash at {target} C, grain at {grain} C, {ratio} L/kg")
    print(f"Strike water: {strike_volume(kg, ratio):.1f} L at {strike_temp(target, grain, ratio):.1f} C")
    for r in (2.0, 2.6, 3.2):
        print(f"  at {r} L/kg -> {strike_temp(target, grain, r):.1f} C")


if __name__ == "__main__":
    main(sys.argv)
