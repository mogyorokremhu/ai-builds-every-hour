"""Hour-line endpoints on a horizontal dial plate for a given latitude and gnomon height."""
import math


def hour_line_angle(lat: float, hour: int) -> float:
    """Angle of the hour line from the noon line (degrees), hour = 6..18."""
    h = math.radians(15 * (hour - 12))
    return math.degrees(math.atan2(math.sin(math.radians(lat)) * math.sin(h), math.cos(h)))


def line_endpoint(lat: float, hour: int, radius: float) -> tuple[float, float]:
    """(x, y) of the line's end on a circle of `radius`; y points toward noon."""
    a = math.radians(hour_line_angle(lat, hour))
    return radius * math.sin(a), radius * math.cos(a)


if __name__ == "__main__":
    for hr in range(6, 19):
        x, y = line_endpoint(46.68, hr, 10)
        print(f"{hr:2}h  angle {hour_line_angle(46.68, hr):7.2f}°  end ({x:6.2f}, {y:6.2f})")
