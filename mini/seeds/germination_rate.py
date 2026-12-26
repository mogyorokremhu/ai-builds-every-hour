"""Germination rate calculator: how many seeds to sow to expect N seedlings.

Usage: python germination_rate.py [germinated sown] [wanted]
"""
import math
import sys


def rate(germinated: int, sown: int) -> float:
    """Fraction of sown seeds that germinated."""
    if sown <= 0:
        raise ValueError("sown must be positive")
    return germinated / sown


def seeds_needed(wanted: int, germination: float, safety: float = 0.1) -> int:
    """Seeds to sow so that `wanted` seedlings appear, with a safety margin."""
    if not 0 < germination <= 1:
        raise ValueError("germination must be in (0, 1]")
    return math.ceil(wanted / germination * (1 + safety))


def main(argv: list[str]) -> None:
    germinated, sown, wanted = (int(a) for a in (argv + ["18", "24", "30"][len(argv):])[:3])
    r = rate(germinated, sown)
    print(f"germination: {r:.0%}")
    print(f"sow {seeds_needed(wanted, r)} seeds for {wanted} seedlings")


if __name__ == "__main__":
    main(sys.argv[1:])
