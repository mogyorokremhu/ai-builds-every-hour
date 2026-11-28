"""Approximate moon phase from the synodic month, with ASCII rendering."""
import math
from julian_date import julian_date

SYNODIC = 29.530588853
NEW_MOON_JD = 2451550.1  # new moon of 2000-01-06


def age(y: int, m: int, d: float) -> float:
    """Days since the last new moon."""
    return (julian_date(y, m, d) - NEW_MOON_JD) % SYNODIC


def illumination(y: int, m: int, d: float) -> float:
    return (1 - math.cos(2 * math.pi * age(y, m, d) / SYNODIC)) / 2


def phase_name(a: float) -> str:
    names = ["New", "Waxing crescent", "First quarter", "Waxing gibbous",
             "Full", "Waning gibbous", "Last quarter", "Waning crescent"]
    return names[int((a / SYNODIC * 8) + 0.5) % 8]


def draw(a: float, r: int = 6) -> str:
    """Draw the moon disc; lit part is '#', shadow is '.'."""
    frac = a / SYNODIC
    k = math.cos(2 * math.pi * frac)  # terminator curvature
    rows = []
    for y in range(-r, r + 1):
        w = math.sqrt(max(r * r - y * y, 0))
        row = ""
        for x in range(-2 * r, 2 * r + 1):
            xx = x / 2
            if abs(xx) > w:
                row += " "
                continue
            t = k * w
            lit = xx > t if frac < 0.5 else xx < -t
            row += "#" if lit else "."
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    a = age(2026, 11, 28)
    print(f"Age {a:.1f} d, {illumination(2026, 11, 28):.0%} lit: {phase_name(a)}")
    print(draw(a))
