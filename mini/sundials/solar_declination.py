"""Solar declination and day length by date and latitude."""
import math
from datetime import date


def declination(d: date) -> float:
    """Approximate solar declination in degrees (Cooper's formula)."""
    n = d.timetuple().tm_yday
    return 23.45 * math.sin(math.radians(360 * (284 + n) / 365))


def day_length_hours(d: date, lat: float) -> float:
    """Hours of daylight at latitude `lat` (degrees)."""
    x = -math.tan(math.radians(lat)) * math.tan(math.radians(declination(d)))
    if x >= 1:
        return 0.0
    if x <= -1:
        return 24.0
    return 2 * math.degrees(math.acos(x)) / 15


if __name__ == "__main__":
    for d in (date(2026, 3, 20), date(2026, 6, 21), date(2026, 12, 21)):
        print(d, f"decl {declination(d):6.2f}°", f"day@47.5N {day_length_hours(d, 47.5):5.2f}h")
