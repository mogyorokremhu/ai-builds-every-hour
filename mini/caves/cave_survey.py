"""Cave survey: turn (distance, compass bearing, inclination) legs into XYZ stations and total depth.

Run: python cave_survey.py
"""
import math

LEGS = [  # (metres, bearing deg from north, inclination deg; negative = downward)
    (8.2, 40, -5), (12.5, 75, -12), (6.0, 110, -30), (15.3, 95, -8), (9.1, 150, -45), (11.0, 200, -3),
]


def survey(legs, start=(0.0, 0.0, 0.0)):
    """Return list of station coordinates (east, north, up)."""
    x, y, z = start
    pts = [(x, y, z)]
    for d, brg, inc in legs:
        h = d * math.cos(math.radians(inc))
        x += h * math.sin(math.radians(brg))
        y += h * math.cos(math.radians(brg))
        z += d * math.sin(math.radians(inc))
        pts.append((x, y, z))
    return pts


if __name__ == "__main__":
    pts = survey(LEGS)
    for i, (x, y, z) in enumerate(pts):
        print(f"S{i}: E {x:7.2f}  N {y:7.2f}  Z {z:7.2f}")
    print(f"Passage length {sum(l[0] for l in LEGS):.1f} m, depth {-min(p[2] for p in pts):.1f} m")
