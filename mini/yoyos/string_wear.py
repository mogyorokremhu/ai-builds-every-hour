"""Estimate yo-yo string life: each throw adds twist wear; string is replaced at a wear limit.

Usage: python string_wear.py [throws_per_day] [wear_per_throw] [limit]
"""
import sys


def days_until_replace(per_day: float, wear: float, limit: float) -> float:
    return limit / (per_day * wear)


def main() -> None:
    per_day = float(sys.argv[1]) if len(sys.argv) > 1 else 200
    wear = float(sys.argv[2]) if len(sys.argv) > 2 else 0.002
    limit = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    d = days_until_replace(per_day, wear, limit)
    print(f"{per_day:.0f} throws/day at {wear} wear each: replace string in {d:.1f} days")


if __name__ == "__main__":
    main()
