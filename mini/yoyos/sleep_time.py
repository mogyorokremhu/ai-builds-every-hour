"""How long does a yo-yo 'sleep' (spin at the string's end)?

Usage: python sleep_time.py [initial_rpm] [friction_decay_per_s]
Angular speed decays exponentially: w(t) = w0 * exp(-k t); a sleeper ends when rpm < 60.
"""
import math
import sys


def sleep_seconds(rpm0: float, k: float, min_rpm: float = 60.0) -> float:
    """Time until the spin falls below min_rpm."""
    if rpm0 <= min_rpm:
        return 0.0
    return math.log(rpm0 / min_rpm) / k


def main() -> None:
    rpm = float(sys.argv[1]) if len(sys.argv) > 1 else 2500.0
    k = float(sys.argv[2]) if len(sys.argv) > 2 else 0.08
    print(f"{rpm:.0f} rpm sleeps about {sleep_seconds(rpm, k):.1f} s")


if __name__ == "__main__":
    main()
