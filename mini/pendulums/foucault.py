"""Foucault pendulum: plane rotation rate and time for a full turn at a given latitude."""
import math

SIDEREAL_DAY_H = 23.9344696


def rotation_rate_deg_per_hour(lat_deg: float) -> float:
    """15.041 deg/h * sin(latitude) (sidereal rate)."""
    return 360 / SIDEREAL_DAY_H * math.sin(math.radians(lat_deg))


def full_turn_hours(lat_deg: float) -> float:
    """Hours for the swing plane to rotate 360 deg (inf at the equator)."""
    s = math.sin(math.radians(lat_deg))
    return math.inf if s == 0 else SIDEREAL_DAY_H / abs(s)


if __name__ == "__main__":
    for name, lat in [("North Pole", 90), ("Paris", 48.85), ("Budapest", 47.5), ("Singapore", 1.35), ("Equator", 0), ("Sydney", -33.87)]:
        print(f"{name:<11} lat {lat:6.2f}: {rotation_rate_deg_per_hour(lat):7.3f} deg/h, full turn {full_turn_hours(lat):7.1f} h")
