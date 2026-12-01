"""Animate a siteswap in ASCII: balls rise and fall over a row of beats.

Usage: python juggling_ascii.py 531 [frames]   (use --static to print one strip)
"""
import sys
import time

from siteswap import parse, is_valid


def schedule(throws: list[int], beats: int) -> list[list[int]]:
    """For each beat, return heights (turns until landing) of balls in the air."""
    n = len(throws)
    air = []
    for b in range(beats):
        row = []
        for past in range(max(0, b - 20), b + 1):
            t = throws[past % n]
            if t > 0 and past + t > b:
                row.append(past + t - b)
        air.append(sorted(row, reverse=True))
    return air


def frame(heights: list[int], top: int) -> str:
    rows = [[" "] * 9 for _ in range(top)]
    for k, h in enumerate(heights):
        r = top - min(h, top)
        col = (k * 2) % 9
        rows[r][col] = "o"
    return "\n".join("".join(r) for r in rows) + "\n" + "\\_/     \\_/"


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "531"
    th = parse(pat)
    if not is_valid(th):
        sys.exit("invalid siteswap")
    n = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 12
    top = max(th) + 1
    for b, hs in enumerate(schedule(th, n)):
        print(f"beat {b}")
        print(frame(hs, top))
        if "--static" not in sys.argv:
            time.sleep(0.25)
