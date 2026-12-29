"""Airtime hill: speed at which riders float off the seat over a crest. Usage: python airtime.py [crest_radius_m]"""
import math
import sys

G = 9.81


def lift_off_speed(radius: float) -> float:
    """Speed (m/s) above which a rider leaves the seat on a crest of the given radius."""
    return math.sqrt(G * radius)


def crest_g(speed: float, radius: float) -> float:
    """Apparent g on a crest: 1 - v^2/(g*r). Negative means ejector airtime."""
    return 1 - speed**2 / (G * radius)


if __name__ == "__main__":
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
    print(f"crest radius {r} m: weightless at {lift_off_speed(r):.1f} m/s")
    for v in (8, 12, 14, 18, 22):
        g = crest_g(v, r)
        print(f"{v:>2} m/s: {g:+.2f} g " + ("(airtime!)" if g < 0 else ""))
