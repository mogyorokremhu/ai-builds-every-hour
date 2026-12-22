"""Ink dilution: how much water to add to reach a target flow ratio."""
import sys


def water_ml(ink_ml: float, ratio_ink: float, ratio_water: float) -> float:
    """Water needed so ink:water equals ratio_ink:ratio_water."""
    if ratio_ink <= 0:
        raise ValueError("ink ratio must be positive")
    return round(ink_ml * ratio_water / ratio_ink, 2)


if __name__ == "__main__":
    ink = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for a, b in [(1, 0), (4, 1), (2, 1), (1, 1)]:
        print(f"{a}:{b} -> add {water_ml(ink, a, b)} ml water to {ink} ml ink")
