"""Approximate equinox/solstice instants (Meeus, low-precision polynomial)."""
from julian_date import julian_date

# (a0, a1, a2, a3, a4) for Y/1000 polynomials, years 1000..3000
TABLE = {
    "March equinox": (2451623.80984, 365242.37404, 0.05169, -0.00411, -0.00057),
    "June solstice": (2451716.56767, 365241.62603, 0.00325, 0.00888, -0.00030),
    "September equinox": (2451810.21715, 365242.01767, -0.11575, 0.00337, 0.00078),
    "December solstice": (2451900.05952, 365242.74049, -0.06223, -0.00823, 0.00032),
}


def jde(name: str, year: int) -> float:
    a0, a1, a2, a3, a4 = TABLE[name]
    y = (year - 2000) / 1000
    return a0 + a1 * y + a2 * y**2 + a3 * y**3 + a4 * y**4


def to_date(jd: float) -> tuple:
    """Julian date -> (Y, M, D, hh, mm) Gregorian."""
    jd += 0.5
    z = int(jd)
    f = jd - z
    a = z
    if z >= 2299161:
        al = int((z - 1867216.25) / 36524.25)
        a = z + 1 + al - al // 4
    b = a + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e)
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    mins = round(f * 1440)
    return year, month, day, mins // 60 % 24, mins % 60


def season_dates(year: int) -> dict:
    return {n: to_date(jde(n, year)) for n in TABLE}


if __name__ == "__main__":
    d = season_dates(2026)
    assert d["March equinox"][:3] == (2026, 3, 20)
    assert d["December solstice"][:3] == (2026, 12, 21)
    for n, (y, m, dd, h, mi) in d.items():
        print(f"{n:18} {y}-{m:02d}-{dd:02d} {h:02d}:{mi:02d} (approx, TT)")
