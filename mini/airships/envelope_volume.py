"""Envelope volume of a streamlined airship hull (prolate spheroid) and the gas needed to fill it."""
import math


def spheroid_volume(length_m: float, diameter_m: float) -> float:
    """Volume (m^3) of a prolate spheroid hull."""
    return math.pi / 6 * length_m * diameter_m ** 2


def fineness_ratio(length_m: float, diameter_m: float) -> float:
    """Length-to-diameter ratio; ~4-6 is typical for rigid airships."""
    return length_m / diameter_m


def fill_volume(length_m: float, diameter_m: float, fullness: float = 0.95) -> float:
    """Gas volume (m^3) at a given fullness fraction."""
    return spheroid_volume(length_m, diameter_m) * fullness


if __name__ == "__main__":
    for l, d in ((60, 14), (100, 20), (245, 41)):
        print(f"{l}x{d} m: V={spheroid_volume(l, d):.0f} m3, fineness {fineness_ratio(l, d):.1f}")
