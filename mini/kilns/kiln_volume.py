"""Kiln interior volume and usable shelf space (about 70% of the chamber)."""
import math


def box_volume_litres(w_cm: float, d_cm: float, h_cm: float) -> float:
    return w_cm * d_cm * h_cm / 1000


def round_volume_litres(diameter_cm: float, h_cm: float) -> float:
    return math.pi * (diameter_cm / 2) ** 2 * h_cm / 1000


def usable_litres(total: float, packing: float = 0.7) -> float:
    return total * packing


if __name__ == "__main__":
    v = box_volume_litres(60, 60, 70)
    print(f"box kiln {v:.0f} L, usable {usable_litres(v):.0f} L")
    print(f"round kiln {round_volume_litres(50, 55):.0f} L")
