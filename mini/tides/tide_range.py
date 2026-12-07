"""Tidal range classification: from range in metres to micro/meso/macro tidal regime.

Run: python tide_range.py [range_m ...]
"""
import sys

# Davies (1964) classification, upper bounds in metres
CLASSES = [(2.0, "micro-tidal"), (4.0, "meso-tidal"), (6.0, "macro-tidal"), (float("inf"), "mega-tidal")]


def classify(range_m: float) -> str:
    """Return the Davies tidal regime name for a tidal range in metres."""
    for upper, name in CLASSES:
        if range_m < upper:
            return name
    return CLASSES[-1][1]


def tidal_range(high: float, low: float) -> float:
    """Range between a high and low water height."""
    return abs(high - low)


if __name__ == "__main__":
    vals = [float(a) for a in sys.argv[1:]] or [0.5, 1.8, 3.2, 5.9, 11.5, 15.0]
    for v in vals:
        print(f"{v:5.1f} m  ->  {classify(v)}")
