"""Toy model of pH falling as lactic acid builds in a vegetable ferment.

Usage: python ph_decay.py [start_ph] [floor_ph] [half_life_days]
"""
import sys


def ph_at(day: float, start: float = 6.0, floor: float = 3.6, half_life: float = 2.5) -> float:
    """pH falls exponentially toward `floor`, closing half the gap every `half_life` days."""
    return floor + (start - floor) * 0.5 ** (day / half_life)


def safe_day(threshold: float = 4.6, **kw) -> float:
    """First day (0.1 resolution) the pH is at or below the safety threshold."""
    d = 0.0
    while ph_at(d, **kw) > threshold:
        d += 0.1
        if d > 365:
            return float("inf")
    return round(d, 1)


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    kw = dict(zip(("start", "floor", "half_life"), a))
    for d in range(0, 15, 2):
        print(f"day {d:>2}: pH {ph_at(d, **kw):.2f}")
    print("below 4.6 on day", safe_day(**kw))
