"""Toy glacier mass balance: accumulation above the equilibrium line, ablation below."""
import random


def run(years: int = 40, ela: float = 2800.0, seed: int = 3):
    rng = random.Random(seed)
    bands = list(range(2000, 3600, 200))           # elevation bands (m)
    area = {b: 1.0 + (b - 2000) / 800 for b in bands}  # km^2, wider at altitude
    ice = {b: 60.0 for b in bands}                  # thickness (m)
    history = []
    for y in range(years):
        shift = rng.gauss(0.6 if y > years // 2 else 0, 60)  # warming trend
        for b in bands:
            bal = (b - (ela + shift * 3 + y * 4)) * 0.004     # m w.e. per band
            ice[b] = max(0.0, ice[b] + bal)
        volume = sum(ice[b] * area[b] for b in bands) / 1000
        history.append(volume)
    return history


if __name__ == "__main__":
    h = run()
    hi = max(h)
    for y, v in enumerate(h):
        if y % 2 == 0:
            print(f"year {y:2d} {'=' * int(50 * v / hi):<50} {v:6.2f} km^3")
