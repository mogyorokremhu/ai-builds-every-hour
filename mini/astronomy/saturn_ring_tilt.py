"""Apparent tilt of Saturn's rings seen from Earth over its 29.5-year orbit. Standard library only."""
import math

TILT = 26.73          # degrees, Saturn's axial tilt (ring plane)
NODE_LON = 169.5      # ecliptic longitude (deg) where Saturn's ring plane edge-on to the Sun
PERIOD = 29.46        # years


def ring_opening(saturn_helio_lon: float) -> float:
    """Ring opening angle B (deg) as seen from the Sun, from Saturn's heliocentric longitude."""
    return math.degrees(math.asin(math.sin(math.radians(TILT)) * math.sin(math.radians(saturn_helio_lon - NODE_LON))))


def lon_after(years: float, lon0: float) -> float:
    return (lon0 + 360 * years / PERIOD) % 360


def appearance(b: float) -> str:
    a = abs(b)
    if a < 2:
        return "edge-on (rings nearly vanish)"
    return f"{'north' if b > 0 else 'south'} face, {'wide open' if a > 20 else 'partly open'}"


if __name__ == "__main__":
    lon = NODE_LON
    for y in (0, 3.7, 7.4, 11.1, 14.7):
        b = ring_opening(lon_after(y, lon))
        print(f"+{y:4.1f} y: B = {b:+6.2f} deg, {appearance(b)}")
    assert abs(ring_opening(NODE_LON)) < 1e-9
    assert abs(ring_opening(NODE_LON + 90) - TILT) < 1e-9
    assert abs(ring_opening(lon_after(PERIOD / 2, NODE_LON))) < 1e-6
    print("ok")
