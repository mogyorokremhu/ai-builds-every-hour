"""Remove wave noise from a tide-gauge series with a moving average and a median despike.

Run: python tide_gauge_filter.py
"""
import math
import random
import statistics


def moving_average(xs: list[float], window: int) -> list[float]:
    """Centered moving average; edges use the available samples."""
    if window < 1:
        raise ValueError("window must be >= 1")
    half = window // 2
    return [sum(xs[max(0, i - half):i + half + 1]) / len(xs[max(0, i - half):i + half + 1])
            for i in range(len(xs))]


def despike(xs: list[float], window: int = 5, thresh: float = 0.4) -> list[float]:
    """Replace samples deviating more than `thresh` m from the local median."""
    half = window // 2
    out = []
    for i, x in enumerate(xs):
        med = statistics.median(xs[max(0, i - half):i + half + 1])
        out.append(med if abs(x - med) > thresh else x)
    return out


def synthetic(n: int = 96, seed: int = 4) -> list[float]:
    rng = random.Random(seed)
    xs = [2.0 + 1.5 * math.cos(2 * math.pi * i / 49.7) + rng.gauss(0, 0.08) for i in range(n)]
    for i in rng.sample(range(n), 4):
        xs[i] += rng.choice([-1, 1]) * 1.2
    return xs


if __name__ == "__main__":
    raw = synthetic()
    clean = moving_average(despike(raw), 5)
    err = lambda s: statistics.pstdev([a - 2.0 - 1.5 * math.cos(2 * math.pi * i / 49.7) for i, a in enumerate(s)])
    print(f"noise raw {err(raw):.3f} m -> filtered {err(clean):.3f} m")
