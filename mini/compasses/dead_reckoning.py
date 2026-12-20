"""Dead reckoning: follow legs of (bearing, distance) and report position.

Run: python dead_reckoning.py
"""
import math


def follow(legs):
    """Each leg is (true bearing in degrees, distance). Returns (east, north) from the start."""
    e = n = 0.0
    for bearing, dist in legs:
        r = math.radians(bearing)
        e += dist * math.sin(r)
        n += dist * math.cos(r)
    return e, n


def home_course(e: float, n: float):
    """Bearing and distance needed to return to the start."""
    return (math.degrees(math.atan2(-e, -n)) % 360, math.hypot(e, n))


if __name__ == "__main__":
    legs = [(90, 3.0), (180, 2.0), (45, 1.5)]
    e, n = follow(legs)
    b, d = home_course(e, n)
    print(f"position: {e:.2f} E, {n:.2f} N")
    print(f"to go home: steer {b:.0f} deg for {d:.2f}")
