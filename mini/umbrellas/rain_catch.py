"""How much rain an umbrella intercepts, with slanted rain from wind."""
import math


def caught_litres(radius_m: float, rain_mm_per_h: float, minutes: float, slant_deg: float = 0.0) -> float:
    """Rain landing on the canopy's projected area; slant reduces the horizontal catch."""
    area = math.pi * radius_m ** 2 * math.cos(math.radians(slant_deg))
    return area * rain_mm_per_h * (minutes / 60)  # mm over m2 == litres


if __name__ == "__main__":
    for slant in (0, 20, 40, 60):
        print(f"slant {slant:2d} deg: {caught_litres(0.6, 10, 30, slant):.3f} L in 30 min")
