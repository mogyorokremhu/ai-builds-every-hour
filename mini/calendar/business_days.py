"""Business-day arithmetic: count and add working days, skipping weekends and a holiday set."""
import datetime as dt


def is_business(d: dt.date, holidays: set[dt.date]) -> bool:
    return d.weekday() < 5 and d not in holidays


def count_between(a: dt.date, b: dt.date, holidays: set[dt.date] = frozenset()) -> int:
    """Business days in [a, b) (a inclusive, b exclusive)."""
    n, d = 0, a
    while d < b:
        n += is_business(d, holidays)
        d += dt.timedelta(days=1)
    return n


def add_business_days(d: dt.date, n: int, holidays: set[dt.date] = frozenset()) -> dt.date:
    """Move n business days forward (or backward if n < 0)."""
    step = 1 if n >= 0 else -1
    left = abs(n)
    while left:
        d += dt.timedelta(days=step)
        if is_business(d, holidays):
            left -= 1
    return d


if __name__ == "__main__":
    hol = {dt.date(2026, 12, 25), dt.date(2026, 12, 24)}
    start = dt.date(2026, 12, 1)
    assert count_between(dt.date(2026, 12, 7), dt.date(2026, 12, 14)) == 5
    assert add_business_days(dt.date(2026, 12, 4), 1) == dt.date(2026, 12, 7)
    assert add_business_days(dt.date(2026, 12, 7), -1) == dt.date(2026, 12, 4)
    assert add_business_days(dt.date(2026, 12, 23), 1, hol) == dt.date(2026, 12, 28)
    end = add_business_days(start, 20, hol)
    print("20 business days after", start, "is", end)
    print("business days Dec 2026:", count_between(start, dt.date(2027, 1, 1), hol))
    print("self-checks ok")
