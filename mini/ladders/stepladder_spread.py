"""Stepladder geometry: leg spread from height and apex angle, and the brace (spreader) length."""
import math


def leg_spread(leg_len: float, apex_deg: float) -> float:
    """Distance between feet for two legs of leg_len meeting at an apex angle."""
    return 2 * leg_len * math.sin(math.radians(apex_deg) / 2)


def height(leg_len: float, apex_deg: float) -> float:
    """Vertical apex height above the floor."""
    return leg_len * math.cos(math.radians(apex_deg) / 2)


def brace_length(leg_len: float, apex_deg: float, fraction: float = 0.5) -> float:
    """Spreader bar joining both legs at `fraction` of the way down from the apex."""
    return leg_spread(leg_len * fraction, apex_deg)


if __name__ == "__main__":
    for apex in (20, 30, 40):
        print(f"{apex} deg apex, 2 m legs: height {height(2, apex):.2f} m, "
              f"spread {leg_spread(2, apex):.2f} m, brace {brace_length(2, apex):.2f} m")
