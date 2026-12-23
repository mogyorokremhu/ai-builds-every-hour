"""Average wait and bunching risk for a tram line.  Usage: python tram_headway.py [headway_min] [cv]"""
import sys


def average_wait(headway: float, cv: float = 0.0) -> float:
    """Mean passenger wait (min) for random arrivals: H/2 * (1 + cv^2)."""
    return headway / 2 * (1 + cv ** 2)


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
    cv = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    print(f"headway {h} min, cv {cv}: average wait {average_wait(h, cv):.2f} min")
    for c in (0, 0.3, 0.6, 1.0):
        print(f"  cv {c:.1f} -> {average_wait(h, c):.2f} min")
