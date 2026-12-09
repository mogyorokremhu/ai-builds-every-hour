"""Fiscal quarters for any fiscal-year start month, with quarter start/end dates."""
import calendar
import datetime


def fiscal_quarter(date: datetime.date, start_month: int = 1) -> tuple[int, int]:
    """(fiscal_year, quarter). Fiscal year is named for the year it ends in (start_month>1)."""
    shifted = (date.month - start_month) % 12
    q = shifted // 3 + 1
    fy = date.year + (1 if start_month > 1 and date.month >= start_month else 0)
    return fy, q


def quarter_bounds(fy: int, q: int, start_month: int = 1) -> tuple[datetime.date, datetime.date]:
    first_year = fy - 1 if start_month > 1 else fy
    m0 = start_month - 1 + (q - 1) * 3
    y, m = first_year + m0 // 12, m0 % 12 + 1
    ey, em0 = divmod(y * 12 + (m - 1) + 2, 12)
    em = em0 + 1
    return datetime.date(y, m, 1), datetime.date(ey, em, calendar.monthrange(ey, em)[1])


if __name__ == "__main__":
    assert fiscal_quarter(datetime.date(2024, 2, 10)) == (2024, 1)
    assert fiscal_quarter(datetime.date(2024, 10, 1), 10) == (2025, 1)  # US federal year
    assert fiscal_quarter(datetime.date(2024, 9, 30), 10) == (2024, 4)
    assert quarter_bounds(2025, 1, 10) == (datetime.date(2024, 10, 1), datetime.date(2024, 12, 31))
    assert quarter_bounds(2024, 1) == (datetime.date(2024, 1, 1), datetime.date(2024, 3, 31))
    for d in (datetime.date(2024, 3, 31), datetime.date(2023, 12, 31)):
        fy, q = fiscal_quarter(d, 7)
        a, b = quarter_bounds(fy, q, 7)
        assert a <= d <= b
    print("fiscal quarters OK")
