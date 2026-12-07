"""Loom waste: warp length needed for a project including take-up and loom waste.

Usage: python loom_waste.py [finished_cm] [takeup_pct] [waste_cm] [pieces]
"""
import sys


def warp_length(finished_cm: float, takeup_pct: float, waste_cm: float, pieces: int = 1) -> float:
    """Warp length = pieces * finished * (1 + takeup) + loom waste."""
    return pieces * finished_cm * (1 + takeup_pct / 100) + waste_cm


def main() -> None:
    a = [float(x) for x in sys.argv[1:5]]
    finished, takeup, waste, pieces = (a + [200, 10, 60, 1][len(a):])[:4]
    print(f"warp length: {warp_length(finished, takeup, waste, int(pieces)):.1f} cm")


if __name__ == "__main__":
    main()
