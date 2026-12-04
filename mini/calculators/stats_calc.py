"""Descriptive statistics calculator for a list of numbers."""
import math
import sys


def describe(xs: list[float]) -> dict[str, float]:
    s = sorted(xs)
    n = len(s)
    mean = sum(s) / n
    median = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
    var = sum((x - mean) ** 2 for x in s) / n
    return {"n": n, "mean": mean, "median": median, "min": s[0], "max": s[-1],
            "stdev": math.sqrt(var)}


if __name__ == "__main__":
    data = [float(a) for a in sys.argv[1:]] or [2, 4, 4, 4, 5, 5, 7, 9]
    for k, v in describe(data).items():
        print(f"{k:>7}: {v:g}")
