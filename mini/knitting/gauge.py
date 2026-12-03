"""Knitting gauge calculator: stitches and rows needed for a target size."""
import math
import sys


def cast_on(width_cm: float, sts_per_10cm: float, multiple: int = 1) -> int:
    """Stitches to cast on, rounded up to a pattern multiple."""
    n = math.ceil(width_cm * sts_per_10cm / 10)
    return n + (-n) % multiple


def rows_needed(height_cm: float, rows_per_10cm: float) -> int:
    return math.ceil(height_cm * rows_per_10cm / 10)


if __name__ == "__main__":
    w, h = float(sys.argv[1]), float(sys.argv[2])
    sts, rws = float(sys.argv[3]), float(sys.argv[4])
    mult = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    print(f"Cast on {cast_on(w, sts, mult)} stitches, knit {rows_needed(h, rws)} rows")
    # usage: python gauge.py 50 30 22 30 4
