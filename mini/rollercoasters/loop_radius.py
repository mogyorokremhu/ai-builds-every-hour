"""Vertical loop: minimum entry speed and the g-force at the bottom. Usage: python loop_radius.py [radius_m]"""
import math
import sys

G = 9.81


def min_top_speed(radius: float) -> float:
    """Slowest speed at the top that keeps riders on the track (v^2 = g*r)."""
    return math.sqrt(G * radius)


def min_entry_speed(radius: float) -> float:
    """Speed at the bottom needed to clear the top: v^2 = 5*g*r (frictionless)."""
    return math.sqrt(5 * G * radius)


def bottom_g(entry_speed: float, radius: float) -> float:
    """Apparent g-force at the bottom of the loop (v^2/(g*r) + 1)."""
    return entry_speed**2 / (G * radius) + 1


if __name__ == "__main__":
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    print(f"radius {r} m: top speed >= {min_top_speed(r):.1f} m/s, entry >= {min_entry_speed(r):.1f} m/s")
    for v in (min_entry_speed(r), 25.0, 30.0):
        print(f"entry {v:.1f} m/s -> {bottom_g(v, r):.1f} g at the bottom")
