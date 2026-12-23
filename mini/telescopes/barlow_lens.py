"""Effect of a Barlow lens on focal length, magnification and field of view.

Run: python barlow_lens.py [focal_mm] [eyepiece_mm] [fov_deg]
"""
import sys


def with_barlow(focal: float, eyepiece: float, fov: float, factor: float):
    mag = focal * factor / eyepiece
    return focal * factor, mag, fov / mag


if __name__ == "__main__":
    f, ep, fov = (float(x) for x in (sys.argv[1:4] or [1200, 25, 52]))
    print("barlow  focal   mag  true FOV")
    for k in (1, 2, 3, 5):
        fl, mag, tf = with_barlow(f, ep, fov, k)
        print(f"{k:>5}x {fl:>6.0f} {mag:>5.0f}x {tf:>6.2f} deg")
