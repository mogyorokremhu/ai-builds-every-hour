"""Telescope focal ratio, magnification and field of view.

Run: python focal_ratio.py [aperture_mm] [focal_length_mm] [eyepiece_mm] [eyepiece_afov_deg]
"""
import sys


def focal_ratio(aperture: float, focal: float) -> float:
    return focal / aperture


def magnification(focal: float, eyepiece: float) -> float:
    return focal / eyepiece


def true_field(afov: float, mag: float) -> float:
    """Approximate true field of view in degrees."""
    return afov / mag


if __name__ == "__main__":
    a, f, e, afov = (float(x) for x in (sys.argv[1:5] or [200, 1200, 25, 52]))
    m = magnification(f, e)
    print(f"f/{focal_ratio(a, f):.1f}  {m:.0f}x  true field {true_field(afov, m):.2f} deg")
    print(f"max useful magnification ~{2 * a:.0f}x, min ~{a / 7:.0f}x (exit pupil 7 mm)")
