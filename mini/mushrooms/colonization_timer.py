"""Estimate mycelium colonisation: days to fully colonise a block, with a doubling-style growth.

Usage: python colonization_timer.py [rate_mm_per_day] [block_diameter_mm] [inoculation_points]
"""
import sys


def days_to_colonise(rate: float, diameter: float, points: int) -> float:
    """Each inoculation point grows a radius at `rate` mm/day; the block is full
    when spheres from `points` evenly spread points cover the block radius share."""
    if rate <= 0 or points < 1:
        raise ValueError("rate must be positive and points >= 1")
    reach = diameter / 2 / points ** (1 / 3)  # radius each point must cover
    return reach / rate


def main() -> None:
    rate = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
    dia = float(sys.argv[2]) if len(sys.argv) > 2 else 150.0
    pts = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    print("points  days")
    for p in sorted({1, 2, 4, 8, pts}):
        d = days_to_colonise(rate, dia, p)
        bar = "#" * int(d)
        print(f"{p:>6}  {d:5.1f} {bar}")
    print(f"Your setup ({pts} point{'s' if pts != 1 else ''}): {days_to_colonise(rate, dia, pts):.1f} days")


if __name__ == "__main__":
    main()
