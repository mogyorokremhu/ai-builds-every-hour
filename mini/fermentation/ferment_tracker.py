"""Track a ferment's age and print readiness windows.

Usage: python ferment_tracker.py [kind] [days_elapsed]
"""
import sys

WINDOWS = {  # kind: (min_days, max_days) at room temperature (~20 C)
    "sauerkraut": (7, 28), "kimchi": (2, 7), "kombucha": (7, 14),
    "pickles": (3, 10), "hot sauce": (7, 30), "kefir": (1, 2),
}


def status(kind: str, days: float) -> str:
    lo, hi = WINDOWS[kind]
    if days < lo:
        return f"{kind}: too young, taste again in {lo - days:g} day(s)"
    if days <= hi:
        return f"{kind}: ready, best before day {hi} (move to the fridge to slow it)"
    return f"{kind}: past its window by {days - hi:g} day(s); check smell and mould"


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) > 1 else "kimchi"
    days = float(sys.argv[2]) if len(sys.argv) > 2 else 3
    if kind not in WINDOWS:
        sys.exit("kinds: " + ", ".join(WINDOWS))
    print(status(kind, days))
