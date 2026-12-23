"""Sagitta (depth) of a parabolic telescope mirror: depth = D^2 / (16 F).

Run: python dob_mirror_depth.py [diameter_mm] [focal_mm]
"""
import sys


def mirror_depth(diameter: float, focal: float) -> float:
    return diameter ** 2 / (16 * focal)


if __name__ == "__main__":
    d, f = (float(x) for x in (sys.argv[1:3] or [203, 1200]))
    print(f"{d:.0f} mm f/{f / d:.1f} mirror is {mirror_depth(d, f):.2f} mm deep at the centre")
