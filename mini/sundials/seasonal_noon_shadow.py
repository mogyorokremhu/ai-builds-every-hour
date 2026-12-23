"""Noon shadow length of a 1 m gnomon through the year at one latitude."""
from datetime import date, timedelta

from gnomon_shadow import noon_altitude, shadow_length
from solar_declination import declination


def yearly_noon_shadows(lat: float, year: int = 2026, step: int = 30) -> list[tuple[date, float]]:
    d, out = date(year, 1, 1), []
    while d.year == year:
        out.append((d, shadow_length(1.0, noon_altitude(lat, declination(d)))))
        d += timedelta(days=step)
    return out


if __name__ == "__main__":
    for d, s in yearly_noon_shadows(46.68):
        print(f"{d}  {s:5.2f} m  " + "#" * int(s * 10))
