"""Pick eyepieces for a telescope: exit pupil and magnification table.

Run: python eyepiece_planner.py [aperture_mm] [focal_length_mm]
"""
import sys

EYEPIECES = [40, 32, 25, 18, 12, 9, 6, 4]


def plan(aperture: float, focal: float):
    for ep in EYEPIECES:
        mag = focal / ep
        pupil = aperture / mag
        use = ("low power / wide field" if pupil > 3.5 else
               "general viewing" if pupil > 1.5 else
               "planets / doubles" if pupil > 0.6 else "too much power")
        yield ep, mag, pupil, use


if __name__ == "__main__":
    a, f = (float(x) for x in (sys.argv[1:3] or [200, 1200]))
    print(f"{'mm':>4} {'mag':>6} {'pupil':>6}  use")
    for ep, mag, pupil, use in plan(a, f):
        print(f"{ep:>4} {mag:>5.0f}x {pupil:>5.1f}  {use}")
