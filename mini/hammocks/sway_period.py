"""Hammock sway period, modelled as a pendulum from the anchor line. Run: python sway_period.py [drop_m]."""
import math
import sys


def sway_period(drop_m: float) -> float:
    """Period (s) of a pendulum whose length is the hammock hanging drop."""
    return 2 * math.pi * math.sqrt(drop_m / 9.81)


if __name__ == "__main__":
    for d in ([float(sys.argv[1])] if len(sys.argv) > 1 else [0.5, 1.0, 1.5, 2.0]):
        print(f"drop {d:.1f} m: period {sway_period(d):.2f} s")
