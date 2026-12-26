"""Estimate how many stamps in a mixed lot are cancelled, using a simple sampling model."""
from __future__ import annotations

import random


def sample_lot(n: int, cancelled_fraction: float, rng: random.Random) -> list[bool]:
    """True = cancelled stamp."""
    return [rng.random() < cancelled_fraction for _ in range(n)]


def estimate(sample: list[bool], lot_size: int, z: float = 1.96) -> tuple[float, float, float]:
    """Return (estimate, low, high) of cancelled stamps in the whole lot (normal approximation)."""
    k, n = sum(sample), len(sample)
    p = k / n
    se = (p * (1 - p) / n) ** 0.5 * (1 - n / lot_size) ** 0.5  # finite population correction
    return p * lot_size, max(0.0, (p - z * se) * lot_size), min(lot_size, (p + z * se) * lot_size)


if __name__ == "__main__":
    rng = random.Random(4)
    lot = sample_lot(1000, 0.37, rng)
    truth = sum(lot)
    est, lo, hi = estimate(rng.sample(lot, 80), 1000)
    print(f"true {truth}, estimated {est:.0f} (95% {lo:.0f}-{hi:.0f})")
    assert 0 <= lo <= est <= hi <= 1000
    assert estimate([True] * 10, 10)[0] == 10
    print("ok")
