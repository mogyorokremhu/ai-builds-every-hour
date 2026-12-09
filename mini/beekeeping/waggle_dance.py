"""Decode a honeybee waggle dance: angle from vertical -> bearing from the sun, duration -> distance."""
import math


def decode(angle_from_vertical: float, waggle_seconds: float, sun_azimuth: float = 180.0):
    """Return (compass bearing in degrees, distance in metres).

    Rule of thumb: ~1 second of waggle run per kilometre (about 1000 m/s).
    """
    bearing = (sun_azimuth + angle_from_vertical) % 360
    return bearing, waggle_seconds * 1000.0


def target(lat: float, lon: float, bearing: float, dist_m: float):
    """Flat-earth estimate of the forage patch coordinates."""
    dlat = dist_m * math.cos(math.radians(bearing)) / 111_320
    dlon = dist_m * math.sin(math.radians(bearing)) / (111_320 * math.cos(math.radians(lat)))
    return lat + dlat, lon + dlon


def main() -> None:
    for angle, secs in [(0, 0.5), (45, 1.2), (-90, 2.0)]:
        b, d = decode(angle, secs)
        la, lo = target(46.68, 21.09, b, d)
        print(f"angle {angle:4d} deg, {secs}s -> bearing {b:5.1f}, {d:6.0f} m, patch at {la:.4f},{lo:.4f}")


if __name__ == "__main__":
    main()
