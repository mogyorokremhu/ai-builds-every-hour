"""Date of Easter (Gregorian) via the Anonymous Gregorian algorithm."""
import datetime


def easter(year: int) -> datetime.date:
    """Return Easter Sunday for a Gregorian year."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month, day = divmod(h + l - 7 * m + 114, 31)
    return datetime.date(year, month, day + 1)


if __name__ == "__main__":
    for y in range(2024, 2031):
        print(y, easter(y).isoformat())
