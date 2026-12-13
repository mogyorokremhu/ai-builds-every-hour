"""When to repot by age: young trees yearly, mature every 2-3 years, old every 3-5 (spring, before buds open)."""
import sys

BANDS = [(5, 1), (15, 2), (30, 3), (10**6, 5)]  # (max tree age in years, repot interval in years)


def interval(age: int) -> int:
    return next(gap for limit, gap in BANDS if age <= limit)


def schedule(age: int, years: int = 12, start_year: int = 2026) -> list:
    gap, out, y = interval(age), [], 0
    while y <= years:
        out.append(start_year + y)
        y += gap
        gap = interval(age + y)
    return out


if __name__ == "__main__":
    a = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print(f"age {a}: repot in spring of", ", ".join(map(str, schedule(a))))
