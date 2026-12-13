"""Panel layout for a paper lantern: width of each of n panels around a cylinder."""
import math


def panel_width(diameter_cm: float, panels: int, overlap_cm: float = 1.0) -> float:
    """Each panel covers its share of the circumference plus a glue overlap."""
    if panels < 3:
        raise ValueError("need at least 3 panels")
    return math.pi * diameter_cm / panels + overlap_cm


if __name__ == "__main__":
    for n in (4, 6, 8, 12):
        print(f"{n} panels on a 20 cm lantern: {panel_width(20, n):.1f} cm each")
