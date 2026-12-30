"""Angle below which a ladder with a side-loaded climber tips instead of sliding."""
import math


def tip_angle_deg(base_width_m: float, climber_offset_m: float, height_m: float) -> float:
    """Sideways lean angle (deg) at which the climber's weight line leaves the base."""
    return math.degrees(math.atan2(base_width_m / 2 - climber_offset_m, height_m))


if __name__ == "__main__":
    for h in (1, 2, 3, 4):
        print(f"height {h} m: tips at {tip_angle_deg(0.5, 0.05, h):5.2f} deg sideways lean")
