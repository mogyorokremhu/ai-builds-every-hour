"""Histogram of Perlin noise values vs. value noise (imports perlin.py). Usage: python histogram.py [samples]"""
import sys

from perlin import Perlin


def histogram(values: list[float], bins: int = 12, lo: float = -1.0, hi: float = 1.0) -> list[int]:
    counts = [0] * bins
    for v in values:
        k = int((min(max(v, lo), hi - 1e-9) - lo) / (hi - lo) * bins)
        counts[k] += 1
    return counts


def show(counts: list[int], lo: float = -1.0, hi: float = 1.0) -> str:
    top = max(counts) or 1
    step = (hi - lo) / len(counts)
    return "\n".join(f"{lo + i * step:+.2f} | {'#' * round(c / top * 40)} {c}" for i, c in enumerate(counts))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    pn = Perlin(11)
    vals = [pn.noise(i * 0.137, i * 0.291) for i in range(n)]
    print(show(histogram(vals)))
