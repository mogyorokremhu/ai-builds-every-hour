"""Count how often each weekday occurs in a date range, in O(1) per weekday."""
import datetime

NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def weekday_counts(a: datetime.date, b: datetime.date) -> dict[str, int]:
    """Inclusive range counts. Full weeks contribute evenly; the remainder is walked (<7 days)."""
    n = (b - a).days + 1
    if n <= 0:
        return {k: 0 for k in NAMES}
    full, rem = divmod(n, 7)
    out = {k: full for k in NAMES}
    for i in range(rem):
        out[NAMES[(a.weekday() + i) % 7]] += 1
    return out


if __name__ == "__main__":
    a, b = datetime.date(2024, 1, 1), datetime.date(2024, 12, 31)
    c = weekday_counts(a, b)
    brute = {k: 0 for k in NAMES}
    d = a
    while d <= b:
        brute[NAMES[d.weekday()]] += 1
        d += datetime.timedelta(1)
    assert c == brute, (c, brute)
    assert weekday_counts(b, a) == {k: 0 for k in NAMES}
    print("weekday counts OK:", c)
