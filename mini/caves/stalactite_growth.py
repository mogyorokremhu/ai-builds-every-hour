"""Stalactite growth: drip-by-drip calcite deposition over thousands of years.

Typical growth is ~0.13 mm/year; faster with more drip water and higher CO2 degassing.
Run: python stalactite_growth.py
"""
import random


def grow(years: int, drip_rate: float = 1.0, seed: int = 1) -> float:
    """Return length in mm after `years`. drip_rate scales the base 0.13 mm/yr rate."""
    rng = random.Random(seed)
    length = 0.0
    for _ in range(years):
        length += 0.13 * drip_rate * rng.uniform(0.6, 1.4)
    return length


if __name__ == "__main__":
    for rate in (0.5, 1.0, 2.0):
        print(f"drip x{rate}: 10,000 yr -> {grow(10000, rate) / 10:.1f} cm, 100,000 yr -> {grow(100000, rate) / 1000:.2f} m")
