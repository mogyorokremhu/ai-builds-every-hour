"""Height at any time between two known tides using a cosine (simple harmonic) curve.

Run: python tide_height_at.py [low_h high_h hours_between hours_after_low]
"""
import math
import sys


def height_at(low: float, high: float, duration_h: float, t_after_low: float) -> float:
    """Cosine interpolation: low at t=0, high at t=duration_h."""
    frac = max(0.0, min(1.0, t_after_low / duration_h))
    return low + (high - low) * (1 - math.cos(math.pi * frac)) / 2


def time_to_height(low: float, high: float, duration_h: float, target: float) -> float:
    """Hours after low water at which the tide reaches `target`."""
    x = (target - low) / (high - low)
    x = max(0.0, min(1.0, x))
    return duration_h * math.acos(1 - 2 * x) / math.pi


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    low, high, dur, t = a if len(a) == 4 else (0.8, 4.6, 6.2, 2.0)
    print(f"height {t} h after low: {height_at(low, high, dur, t):.2f} m")
    mid = (low + high) / 2
    print(f"mid-tide ({mid:.2f} m) reached at {time_to_height(low, high, dur, mid):.2f} h")
    for h in range(int(dur) + 1):
        print(f"  t={h}h  {height_at(low, high, dur, h):.2f} m")
