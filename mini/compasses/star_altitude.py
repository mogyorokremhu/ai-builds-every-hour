"""Estimate latitude from the Pole Star (Polaris) altitude.

Run: python star_altitude.py [altitude_degrees]
Polaris sits about 0.7 degrees from the celestial pole, so its altitude
is roughly your latitude (north hemisphere). A small correction is
applied depending on where Polaris is in its little circle.
"""
import sys

OFFSET = 0.7  # degrees from the pole (approximate, current epoch)


def latitude(altitude: float, hour_angle: float = 0.0) -> float:
    """Latitude from Polaris altitude; hour_angle is the local sidereal
    angle of Polaris in degrees (0 = Polaris straight above the pole)."""
    import math
    return altitude - OFFSET * math.cos(math.radians(hour_angle))


if __name__ == "__main__":
    alt = float(sys.argv[1]) if len(sys.argv) > 1 else 47.5
    for ha in (0, 90, 180, 270):
        print(f"hour angle {ha:3d}: latitude {latitude(alt, ha):6.2f}")
