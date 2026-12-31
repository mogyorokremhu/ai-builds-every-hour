"""Moon age since new moon and illuminated fraction from a calendar date. Standard library only."""
import math
from datetime import date

SYNODIC = 29.530588853
REF_NEW_MOON = date(2000, 1, 6)  # a known new moon (approx.)


def moon_age(d: date) -> float:
    return ((d - REF_NEW_MOON).days % SYNODIC)


def illuminated_fraction(d: date) -> float:
    return (1 - math.cos(2 * math.pi * moon_age(d) / SYNODIC)) / 2


if __name__ == "__main__":
    for d in [date(2026, 12, 31), date(2027, 1, 1), date(2027, 1, 15)]:
        print(d, f"age {moon_age(d):5.1f} d, lit {illuminated_fraction(d):5.1%}")
    assert illuminated_fraction(REF_NEW_MOON) < 0.01
    assert illuminated_fraction(date(2000, 1, 21)) > 0.95
