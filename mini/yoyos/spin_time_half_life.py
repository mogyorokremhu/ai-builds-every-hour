"""Spin-rate half-life from two measurements, and the time left until it drops below a target.

Usage: python spin_time_half_life.py [w0_rpm] [w1_rpm] [dt_s] [target_rpm]
Assumes exponential decay of spin rate.
"""
import math
import sys


def half_life(w0: float, w1: float, dt: float) -> float:
    """Seconds for the spin rate to halve, from two readings dt seconds apart."""
    return dt * math.log(2) / math.log(w0 / w1)


def time_to(w0: float, half: float, target: float) -> float:
    """Seconds from w0 until the rate reaches target."""
    return half * math.log2(w0 / target)


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    w0, w1, dt, tgt = (a + [2400, 1900, 5, 600][len(a):])[:4]
    h = half_life(w0, w1, dt)
    print(f"half-life {h:.1f} s; {tgt:.0f} rpm reached after {time_to(w0, h, tgt):.1f} s")


if __name__ == "__main__":
    main()
