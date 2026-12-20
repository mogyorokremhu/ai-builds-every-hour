"""Twill line angle from ends/cm, picks/cm and the twill step (e.g. 2/1 steps one end per pick)."""
import math
import sys


def twill_angle(ends_per_cm: float, picks_per_cm: float, step: int = 1) -> float:
    """Angle (degrees from the weft) of the diagonal: each pick shifts `step` ends."""
    if min(ends_per_cm, picks_per_cm) <= 0 or step <= 0:
        raise ValueError("densities and step must be positive")
    dx = step / ends_per_cm
    dy = 1 / picks_per_cm
    return math.degrees(math.atan2(dy, dx))


if __name__ == "__main__":
    e, p = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (24.0, 20.0)
    for s in (1, 2, 3):
        print(f"step {s}: {twill_angle(e, p, s):.1f} degrees")
