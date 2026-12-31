"""Stilt walking: how far the centre of mass may lean before tipping over the stilt tips."""
import math


def tip_angle(foot_half_width_m: float, com_height_m: float) -> float:
    """Lean angle (degrees) at which the centre of mass passes over the edge of the support."""
    return math.degrees(math.atan2(foot_half_width_m, com_height_m))


if __name__ == "__main__":
    for h in (1.0, 1.5, 2.0, 3.0):
        print(f"COM at {h:.1f} m, tip width 0.1 m: tips at {tip_angle(0.1, h):.1f} degrees")
