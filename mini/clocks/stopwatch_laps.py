"""Lap statistics from a list of split times (seconds) given as arguments."""
import sys


def fmt(s: float) -> str:
    m, sec = divmod(s, 60)
    return f"{int(m)}:{sec:05.2f}"


def laps(splits: list[float]) -> list[float]:
    return [b - a for a, b in zip([0.0] + splits, splits)]


if __name__ == "__main__":
    splits = sorted(float(x) for x in sys.argv[1:]) or [31.2, 62.9, 93.8, 126.1]
    ls = laps(splits)
    best, worst = min(ls), max(ls)
    for i, l in enumerate(ls, 1):
        tag = " best" if l == best else " worst" if l == worst else ""
        print(f"lap {i}: {fmt(l)}{tag}")
    print(f"total {fmt(splits[-1])}  mean {fmt(sum(ls)/len(ls))}")
