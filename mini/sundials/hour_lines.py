"""Hour-line angles for a horizontal sundial: tan(a) = sin(lat) * tan(15° * h)."""
import math


def hour_line_angle(lat: float, hours_from_noon: float) -> float:
    """Angle (degrees from the noon line) of the hour line."""
    h = math.radians(15 * hours_from_noon)
    return math.degrees(math.atan(math.sin(math.radians(lat)) * math.tan(h)))


if __name__ == "__main__":
    lat = 47.5
    print(f"Horizontal sundial at latitude {lat}°")
    for h in range(1, 7):
        print(f"  {12 - h:2d}:00 / {12 + h:2d}:00  ->  {hour_line_angle(lat, h):6.2f}°")
