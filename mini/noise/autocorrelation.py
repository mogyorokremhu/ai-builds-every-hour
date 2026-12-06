"""Autocorrelation of a 1D Perlin signal vs white noise: shows noise smoothness (imports perlin.py).
Usage: python autocorrelation.py [n] [max_lag]"""
import random
import sys

from perlin import Perlin


def autocorr(xs: list[float], lag: int) -> float:
    n = len(xs)
    mean = sum(xs) / n
    var = sum((x - mean) ** 2 for x in xs) or 1.0
    return sum((xs[i] - mean) * (xs[i + lag] - mean) for i in range(n - lag)) / var


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    maxlag = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    pn = Perlin(5)
    smooth = [pn.noise(i * 0.05, 0.5) for i in range(n)]
    rng = random.Random(1)
    white = [rng.uniform(-1, 1) for _ in range(n)]
    print("lag  perlin  white")
    for lag in range(maxlag + 1):
        a, b = autocorr(smooth, lag), autocorr(white, lag)
        print(f"{lag:>3}  {a:+.3f}  {b:+.3f}  {'#' * max(0, round(a * 30))}")
