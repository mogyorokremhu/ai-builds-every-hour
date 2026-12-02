"""Greenwich and local mean sidereal time from a UTC date-time."""
from julian_date import julian_date


def gmst_hours(y: int, m: int, d: int, hh: float = 0, mm: float = 0, ss: float = 0) -> float:
    """Greenwich mean sidereal time in hours [0, 24)."""
    jd = julian_date(y, m, d + (hh + mm / 60 + ss / 3600) / 24)
    t = (jd - 2451545.0) / 36525
    deg = 280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * t * t - t**3 / 38710000
    return (deg % 360) / 15


def lst_hours(gmst: float, east_longitude_deg: float) -> float:
    return (gmst + east_longitude_deg / 15) % 24


def hms(h: float) -> str:
    s = round(h * 3600)
    return f"{s // 3600 % 24:02d}h{s // 60 % 60:02d}m{s % 60:02d}s"


if __name__ == "__main__":
    # Meeus example: 1987-04-10 00:00 UT -> 13h10m46.4s
    g = gmst_hours(1987, 4, 10)
    assert abs(g * 3600 - (13 * 3600 + 10 * 60 + 46.37)) < 1.0, hms(g)
    print("GMST 1987-04-10 0h UT:", hms(g))
    print("GMST 2026-12-02 12:00 UT:", hms(gmst_hours(2026, 12, 2, 12)))
    print("LST at Budapest (19.04E):", hms(lst_hours(gmst_hours(2026, 12, 2, 12), 19.04)))
