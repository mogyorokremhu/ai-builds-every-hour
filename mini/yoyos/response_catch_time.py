"""Time for a yo-yo to climb back to the hand once the string catches the axle.

Usage: python response_catch_time.py [string_len_m] [spin_rps] [axle_radius_mm]
"""
import math
import sys


def climb_time(length: float, spin_rps: float, axle_r_mm: float) -> float:
    """Seconds to wind the string back: turns needed = length / (2*pi*r), at the spin rate."""
    r = axle_r_mm / 1000
    return (length / (2 * math.pi * r)) / spin_rps


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    length, spin, r = (a + [0.8, 40.0, 3.0][len(a):])[:3]
    print(f"climb time {climb_time(length, spin, r):.2f} s")


if __name__ == "__main__":
    main()
