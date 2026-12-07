"""Shadow length of a vertical gnomon through the day.

Usage: python shadow_length_table.py [gnomon_cm] [latitude_deg] [declination_deg]
"""
import math
import sys


def shadow(h: float, lat: float, dec: float, hour: float) -> float | None:
    """Shadow length (same unit as h) at solar hour (12 = noon); None if sun below horizon."""
    phi, d, w = map(math.radians, (lat, dec, (hour - 12) * 15))
    sin_alt = math.sin(phi) * math.sin(d) + math.cos(phi) * math.cos(d) * math.cos(w)
    if sin_alt <= 0.01:
        return None
    return h * math.sqrt(1 - sin_alt**2) / sin_alt


def main() -> None:
    a = [float(x) for x in sys.argv[1:4]]
    h, lat, dec = (a + [100, 47.5, 0][len(a):])[:3]
    for hr in range(6, 19):
        s = shadow(h, lat, dec, hr)
        print(f"{hr:02d}:00  " + ("sun down" if s is None else f"{s:7.1f}"))


if __name__ == "__main__":
    main()
