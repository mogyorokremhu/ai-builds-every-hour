"""Apply variation and deviation to convert compass <-> true headings.

Run: python compass_error.py [compass_heading] [variation] [deviation]
East errors are positive. Memory aid: "Can Dead Men Vote Twice" -
Compass, Deviation, Magnetic, Variation, True (add easterly going right).
"""
import sys


def to_true(compass: float, deviation: float, variation: float) -> float:
    """Compass -> magnetic (add deviation) -> true (add variation)."""
    return (compass + deviation + variation) % 360


def to_compass(true: float, deviation: float, variation: float) -> float:
    return (true - variation - deviation) % 360


if __name__ == "__main__":
    c, var, dev = (float(a) for a in (sys.argv[1:4] or [90, 5, -2]))
    t = to_true(c, dev, var)
    print(f"compass {c:.0f} -> true {t:.0f}; back again: {to_compass(t, dev, var):.0f}")
