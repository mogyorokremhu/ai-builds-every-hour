"""Light grasp of a telescope compared with the dark-adapted eye.

Run: python light_gathering.py [aperture_mm]
"""
import math
import sys

EYE_PUPIL_MM = 7.0


def light_ratio(aperture_mm: float) -> float:
    """Times more light than the naked eye collects."""
    return (aperture_mm / EYE_PUPIL_MM) ** 2


def magnitude_gain(aperture_mm: float) -> float:
    """Extra limiting magnitude over the naked eye."""
    return 2.5 * math.log10(light_ratio(aperture_mm))


if __name__ == "__main__":
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 200
    print(f"{a:.0f} mm gathers {light_ratio(a):.0f}x the light of the eye (+{magnitude_gain(a):.1f} mag)")
