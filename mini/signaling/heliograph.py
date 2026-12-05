"""Heliograph: sun-flash signalling, mirror geometry and range estimate."""
import math


def mirror_angle(sun_azimuth: float, target_azimuth: float) -> float:
    """Mirror normal azimuth that bounces sunlight toward the target (degrees)."""
    back_sun = (sun_azimuth + 180.0) % 360.0  # direction toward the sun
    return ((back_sun + target_azimuth) / 2.0) % 360.0


def beam_spread_km(mirror_cm: float, distance_km: float) -> float:
    """Sun's disc is ~0.53 deg, so the spot is roughly distance*tan(0.53 deg) wide."""
    return distance_km * math.tan(math.radians(0.53)) + mirror_cm / 100000.0


def horizon_km(h1_m: float, h2_m: float) -> float:
    """Line-of-sight distance between two raised stations."""
    return 3.57 * (math.sqrt(h1_m) + math.sqrt(h2_m))


if __name__ == "__main__":
    print("mirror normal:", mirror_angle(135, 20))
    print("spot width at 50 km: %.2f km" % beam_spread_km(10, 50))
    print("line of sight, 300 m + 200 m hills: %.1f km" % horizon_km(300, 200))
