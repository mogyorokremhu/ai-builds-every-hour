"""Force the pivot must supply for a loaded seesaw.

Usage: python pivot_reaction.py [weight ...]   (newtons; plank weight added at its centre)
"""
import sys


def pivot_reaction(loads: list[float], plank: float = 100.0) -> float:
    """Upward force from the pivot when the seesaw is static."""
    return sum(loads) + plank


def main() -> None:
    loads = [float(a) for a in sys.argv[1:]] or [300.0, 200.0]
    print(f"pivot supplies {pivot_reaction(loads):.1f} N")


if __name__ == "__main__":
    main()
