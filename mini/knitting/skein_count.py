"""Skein count: how many skeins a project needs, with a safety margin."""
import math


def skeins_needed(total_m: float, skein_m: float, margin: float = 0.1) -> int:
    """Whole skeins covering `total_m` metres plus a fractional margin."""
    if total_m <= 0 or skein_m <= 0:
        raise ValueError("lengths must be positive")
    return math.ceil(total_m * (1 + margin) / skein_m)


if __name__ == "__main__":
    for total in (300, 750, 1200):
        print(f"{total} m -> {skeins_needed(total, 200)} skeins of 200 m")
