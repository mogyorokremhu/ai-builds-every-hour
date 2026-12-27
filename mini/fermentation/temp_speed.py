"""How fermentation speed scales with temperature (Q10 model: speed doubles per 10 C).

Usage: python temp_speed.py [days_at_20C]
"""
import sys


def days_at(temp_c: float, days_ref: float = 5.0, ref_c: float = 20.0, q10: float = 2.0) -> float:
    """Days needed at temp_c given days_ref at ref_c, using a Q10 model."""
    return days_ref / q10 ** ((temp_c - ref_c) / 10)


if __name__ == "__main__":
    ref = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    for t in (10, 15, 18, 20, 22, 25, 30):
        print(f"{t:>2} C: {days_at(t, ref):5.1f} days")
