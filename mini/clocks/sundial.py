"""Sundial shadow length and direction from latitude, day of year and solar hour."""
import math
import sys


def declination(day_of_year: int) -> float:
    """Approximate solar declination in degrees."""
    return -23.44 * math.cos(math.radians(360 / 365 * (day_of_year + 10)))


def shadow(lat: float, day: int, hour: float, gnomon: float = 1.0) -> tuple[float, float] | None:
    """Return (shadow length, shadow azimuth deg from north) or None at night."""
    phi, d = math.radians(lat), math.radians(declination(day))
    h = math.radians(15 * (hour - 12))
    sin_alt = math.sin(phi) * math.sin(d) + math.cos(phi) * math.cos(d) * math.cos(h)
    if sin_alt <= 0.01:
        return None
    alt = math.asin(sin_alt)
    az = math.atan2(math.sin(h), math.cos(h) * math.sin(phi) - math.tan(d) * math.cos(phi))
    sun_az = (math.degrees(az) + 180) % 360
    return gnomon / math.tan(alt), (sun_az + 180) % 360


if __name__ == "__main__":
    lat = float(sys.argv[1]) if len(sys.argv) > 1 else 47.5
    day = int(sys.argv[2]) if len(sys.argv) > 2 else 172
    for hr in range(6, 19):
        r = shadow(lat, day, hr)
        print(f"{hr:02d}:00  " + (f"length {r[0]:6.2f}  azimuth {r[1]:5.1f}" if r else "no shadow"))
