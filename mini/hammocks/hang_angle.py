"""Hammock hang angle: rope tension for a given sag angle. Run: python hang_angle.py [weight_kg] [angle_deg]."""
import math
import sys


def rope_tension(weight_kg: float, angle_deg: float) -> float:
    """Tension (N) in each suspension rope; angle is measured from horizontal."""
    if not 0 < angle_deg <= 90:
        raise ValueError("angle must be in (0, 90]")
    return weight_kg * 9.81 / (2 * math.sin(math.radians(angle_deg)))


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 90
    for a in ([float(sys.argv[2])] if len(sys.argv) > 2 else [10, 15, 30, 45]):
        print(f"{w:.0f} kg at {a:>4.0f} deg: {rope_tension(w, a):7.0f} N per rope")
