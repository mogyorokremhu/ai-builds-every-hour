"""Approximate sunrise/sunset in solar time and clock time for a latitude, longitude and day."""
import math
from datetime import date

from solar_declination import declination, day_length_hours
from noon_time import solar_noon_minutes, fmt


def sunrise_sunset(d: date, lat: float, lon: float, tz_hours: float) -> tuple[float, float]:
    """Return (sunrise, sunset) in minutes after midnight standard time (polar cases clamp to 0/1440)."""
    noon = solar_noon_minutes(lon, tz_hours, d.timetuple().tm_yday)
    half = day_length_hours(d, lat) * 30  # half the day in minutes
    return max(0.0, noon - half), min(1440.0, noon + half)


if __name__ == "__main__":
    for d in (date(2026, 3, 20), date(2026, 6, 21), date(2026, 12, 21)):
        rise, sset = sunrise_sunset(d, 46.68, 21.09, 1)  # Békéscsaba
        print(f"{d}: rise {fmt(rise)} set {fmt(sset)} (decl {declination(d):+.1f}°)")
