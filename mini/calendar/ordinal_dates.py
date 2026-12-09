"""Ordinal dates: day-of-year <-> (month, day), self-checked against datetime."""
import datetime

CUM = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]


def is_leap(y: int) -> bool:
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def to_ordinal(y: int, m: int, d: int) -> int:
    """Day of the year (1-based)."""
    return CUM[m - 1] + d + (1 if m > 2 and is_leap(y) else 0)


def from_ordinal(y: int, n: int) -> tuple[int, int]:
    """(month, day) for ordinal n in year y."""
    for m in range(12, 0, -1):
        start = CUM[m - 1] + (1 if m > 2 and is_leap(y) else 0)
        if n > start:
            return m, n - start
    raise ValueError("ordinal out of range")


if __name__ == "__main__":
    for y in (1900, 2000, 2023, 2024):
        for n in range(1, (366 if is_leap(y) else 365) + 1):
            m, d = from_ordinal(y, n)
            assert datetime.date(y, m, d).timetuple().tm_yday == n
            assert to_ordinal(y, m, d) == n
    print("ordinal dates OK; 2024-12-31 ->", to_ordinal(2024, 12, 31))
