"""Seed spacing: how many plants fit in a bed, square-grid vs staggered rows.

Usage: python seed_spacing.py [bed_width_cm bed_length_cm spacing_cm]
"""
import math
import sys


def square_grid(width: float, length: float, spacing: float) -> int:
    """Plants on a square grid with `spacing` between neighbours."""
    return (int(width // spacing) + 1) * (int(length // spacing) + 1)


def staggered(width: float, length: float, spacing: float) -> int:
    """Plants in offset rows (rows are spacing*sqrt(3)/2 apart)."""
    row_gap = spacing * math.sqrt(3) / 2
    rows = int(length // row_gap) + 1
    total = 0
    for r in range(rows):
        usable = width - (spacing / 2 if r % 2 else 0)
        total += int(usable // spacing) + 1
    return total


def main(argv: list[str]) -> None:
    w, l, s = (float(a) for a in (argv + ["120", "300", "25"][len(argv):])[:3])
    print(f"square grid: {square_grid(w, l, s)} plants")
    print(f"staggered:   {staggered(w, l, s)} plants")


if __name__ == "__main__":
    main(sys.argv[1:])
