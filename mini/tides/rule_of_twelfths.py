"""Rule of twelfths: estimate tide height between low and high water.

Usage: python rule_of_twelfths.py [range_m] [hours]
"""
import sys

FRACTIONS = (1, 2, 3, 3, 2, 1)


def rise(range_m: float, hours_after_low: int) -> float:
    """Rise above low water after whole hours (0-6) using the 1-2-3-3-2-1 rule."""
    if not 0 <= hours_after_low <= 6:
        raise ValueError("hours must be 0..6")
    return range_m * sum(FRACTIONS[:hours_after_low]) / 12


def main() -> None:
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 4.8
    print(f"Tidal range {r} m")
    for h in range(7):
        v = rise(r, h)
        print(f"+{h}h  {v:5.2f} m  " + "#" * round(v * 6))


if __name__ == "__main__":
    main()
