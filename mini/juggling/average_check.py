"""Quick siteswap sanity check via the averaging theorem and the landing-schedule test.

Usage: python average_check.py 531 441 432
"""
import sys


def check(pattern: str) -> str:
    site = [int(c, 36) for c in pattern]
    n = len(site)
    total = sum(site)
    if total % n:
        return f"{pattern}: average {total}/{n} is not an integer -> invalid"
    landings = [(i + t) % n for i, t in enumerate(site)]
    if len(set(landings)) != n:
        clash = sorted({x for x in landings if landings.count(x) > 1})
        return f"{pattern}: average {total // n} ok, but beats {clash} get two balls -> invalid"
    return f"{pattern}: valid, {total // n} balls, period {n}"


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["531", "441", "432", "3", "51"]:
        print(check(arg))
