"""Rough difficulty score for a vanilla siteswap: heights, variance, period."""
import statistics
import sys


def difficulty(s: str) -> float:
    t = [int(c) if c.isdigit() else ord(c) - 87 for c in s]
    spread = statistics.pstdev(t) if len(t) > 1 else 0
    return round(max(t) * 1.5 + spread * 2 + len(t) * 0.5, 2)


if __name__ == "__main__":
    for pat in sys.argv[1:] or ["3", "441", "531", "97531", "744"]:
        print(f"{pat:8} difficulty={difficulty(pat)}")
