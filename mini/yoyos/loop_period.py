"""Time for one full up-and-down cycle of a yo-yo, from a drop height and an upward return fraction.

Usage: python loop_period.py [descent_s] [return_fraction]
"""
import sys


def loop_period(descent: float, return_fraction: float = 0.9) -> float:
    """Descent time plus climb time; the climb is slower by 1/sqrt(return_fraction) when energy is lost."""
    if not 0 < return_fraction <= 1:
        raise ValueError("return_fraction must be in (0, 1]")
    return descent + descent / return_fraction ** 0.5


def loops_per_minute(descent: float, return_fraction: float = 0.9) -> float:
    return 60.0 / loop_period(descent, return_fraction)


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
    r = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
    print(f"period {loop_period(d, r):.3f} s, {loops_per_minute(d, r):.1f} loops/min")
