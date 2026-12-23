"""Ski carving turn radius from sidecut radius and edge angle: R = r * cos(angle)."""
import math


def turn_radius(sidecut_m: float, edge_deg: float) -> float:
    """Ideal carved radius for a given sidecut radius and edge angle."""
    return sidecut_m * math.cos(math.radians(edge_deg))


if __name__ == "__main__":
    for a in (20, 40, 60, 75):
        print(f"edge {a:2d} deg -> radius {turn_radius(16, a):5.1f} m")
