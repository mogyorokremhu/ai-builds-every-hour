"""Streak analysis: longest win/loss runs and current streak from a W/L string."""
from itertools import groupby
import random


def streaks(results: str) -> dict:
    runs = [(k, len(list(g))) for k, g in groupby(results)]
    best = {c: max((n for k, n in runs if k == c), default=0) for c in "WL"}
    cur = runs[-1] if runs else ("", 0)
    return {"longest_W": best["W"], "longest_L": best["L"], "current": f"{cur[0]}{cur[1]}"}


if __name__ == "__main__":
    rng = random.Random(3)
    season = "".join("W" if rng.random() < 0.55 else "L" for _ in range(82))
    print(season)
    print(streaks(season))
