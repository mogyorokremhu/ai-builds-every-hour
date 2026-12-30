"""Speed of a yo-yo thrown downward: v(t) at the end of the string given a throw speed.

Usage: python throw_speed.py [throw_mps] [accel_mps2] [string_m]
"""
import math
import sys


def end_speed(v0: float, a: float, length: float) -> float:
    return math.sqrt(v0 * v0 + 2 * a * length)


def main() -> None:
    v0 = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
    s = float(sys.argv[3]) if len(sys.argv) > 3 else 0.9
    v = end_speed(v0, a, s)
    print(f"end speed {v:.2f} m/s, travel time {(v - v0) / a if a else s / v0:.3f} s")


if __name__ == "__main__":
    main()
