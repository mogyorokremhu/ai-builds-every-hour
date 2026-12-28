"""Tide pole: turn a staff reading with painted marks into a tide height above chart datum.

Run: python tide_pole_marks.py [reading_m pole_zero_offset_m]
"""
import sys


def height_above_datum(reading: float, zero_offset: float) -> float:
    """Pole zero sits `zero_offset` metres above (positive) or below chart datum."""
    return reading + zero_offset


def marks(zero_offset: float, top: float = 4.0, step: float = 0.5):
    """List (pole_reading, datum_height) for each painted mark."""
    out, r = [], 0.0
    while r <= top + 1e-9:
        out.append((round(r, 2), round(r + zero_offset, 2)))
        r += step
    return out


def trend(readings):
    """Rising / falling / slack from the last two readings."""
    if len(readings) < 2:
        return "unknown"
    d = readings[-1] - readings[-2]
    return "slack" if abs(d) < 0.02 else ("rising" if d > 0 else "falling")


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    reading, off = a if len(a) == 2 else (1.7, -0.3)
    print(f"reading {reading} m -> {height_above_datum(reading, off):.2f} m above datum")
    for r, h in marks(off, 2.0):
        print(f"  mark {r:4.1f} -> {h:5.2f}")
    print("trend:", trend([1.4, 1.55, reading]))
