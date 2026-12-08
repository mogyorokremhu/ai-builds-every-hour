"""Estimate headband cord/thread length for a book's spine width."""
import sys


def headband(spine_mm: float, wraps_per_cm: float = 6.0, thread_per_wrap_mm: float = 12.0):
    """Return (wraps, thread length in mm) with 20% allowance for tails."""
    wraps = round(spine_mm / 10 * wraps_per_cm)
    return wraps, round(wraps * thread_per_wrap_mm * 1.2)


if __name__ == "__main__":
    s = float(sys.argv[1]) if len(sys.argv) > 1 else 30
    w, t = headband(s)
    print(f"spine {s} mm -> {w} wraps, ~{t} mm thread")
