"""Approximate sunrise/sunset times (NOAA-style algorithm, standard library only)."""
import math
from datetime import date


def sun_times(d: date, lat: float, lon: float) -> tuple[float, float]:
    """Return (sunrise, sunset) in UTC decimal hours for a date and location.

    Longitude is positive east. Returns (nan, nan) for polar day/night.
    """
    n = d.timetuple().tm_yday
    g = 2 * math.pi / 365 * (n - 1)
    eqtime = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                       - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g)
            - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
            - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    phi = math.radians(lat)
    cos_ha = (math.cos(math.radians(90.833)) / (math.cos(phi) * math.cos(decl))
              - math.tan(phi) * math.tan(decl))
    if abs(cos_ha) > 1:
        return float("nan"), float("nan")
    ha = math.degrees(math.acos(cos_ha))
    rise = (720 - 4 * (lon + ha) - eqtime) / 60
    sset = (720 - 4 * (lon - ha) - eqtime) / 60
    return rise, sset


def fmt(h: float) -> str:
    if math.isnan(h):
        return "--:--"
    h %= 24
    return f"{int(h):02d}:{int(round((h % 1) * 60)) % 60:02d}"


if __name__ == "__main__":
    for name, lat, lon in [("Budapest", 47.5, 19.04), ("Quito", -0.18, -78.47), ("Tromso", 69.65, 18.96)]:
        r, s = sun_times(date(2026, 6, 21), lat, lon)
        print(f"{name:9s} 2026-06-21 rise {fmt(r)} UTC  set {fmt(s)} UTC")
    r, s = sun_times(date(2026, 6, 21), 47.5, 19.04)
    assert 2.5 < r < 3 and 18 < s < 19.5
