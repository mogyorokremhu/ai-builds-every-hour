"""Length of civil/nautical/astronomical twilight by latitude and solar declination. Standard library only."""
import math


def hour_angle(lat: float, dec: float, alt: float) -> float:
    la, de, al = map(math.radians, (lat, dec, alt))
    x = (math.sin(al) - math.sin(la) * math.sin(de)) / (math.cos(la) * math.cos(de))
    return math.degrees(math.acos(max(-1, min(1, x)))) if abs(x) <= 1 else float("nan")


def twilight_minutes(lat: float, dec: float, depth: float) -> float:
    """Minutes between sunset (-0.833 deg) and the Sun reaching -depth degrees."""
    a, b = hour_angle(lat, dec, -0.833), hour_angle(lat, dec, -depth)
    return (b - a) * 4


if __name__ == "__main__":
    for lat in (0, 46.7, 60):
        print(f"lat {lat}: civil {twilight_minutes(lat, 0, 6):.0f} min at equinox")
    assert twilight_minutes(0, 0, 6) < twilight_minutes(60, 0, 6)
    assert twilight_minutes(46.7, 0, 18) > twilight_minutes(46.7, 0, 12) > twilight_minutes(46.7, 0, 6)
