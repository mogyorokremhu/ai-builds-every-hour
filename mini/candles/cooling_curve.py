"""Newton cooling of poured wax: minutes until it reaches a target temperature.

Usage: python cooling_curve.py [pour_c room_c target_c k_per_min]
"""
import math
import sys


def temp_at(t_min: float, pour: float, room: float, k: float) -> float:
    """Temperature after t_min minutes (Newton's law of cooling)."""
    return room + (pour - room) * math.exp(-k * t_min)


def minutes_to(target: float, pour: float, room: float, k: float) -> float:
    """Minutes for the wax to cool to `target` (must be between room and pour)."""
    if not room < target < pour:
        raise ValueError("target must lie between room and pour temperature")
    return math.log((pour - room) / (target - room)) / k


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:5]] or [65.0, 20.0, 40.0, 0.03]
    print(f"{minutes_to(a[2], a[0], a[1], a[3]):.0f} min to cool from {a[0]}C to {a[2]}C")
    for t in (0, 15, 30, 60, 120):
        print(f"  t={t:3d} min: {temp_at(t, a[0], a[1], a[3]):.1f} C")
