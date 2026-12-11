"""Toy model of bag pressure: arm squeeze vs reed airflow, simulated second by second."""
import random


def simulate(seconds: int = 20, seed: int = 1, target: float = 3.0) -> list[float]:
    """Pressure (kPa) with leaky bag, steady blowing and a piper correcting by squeeze."""
    rng = random.Random(seed)
    p = target
    history = []
    for _ in range(seconds):
        leak = 0.08 * p
        blow = rng.uniform(0.15, 0.35)
        squeeze = max(0.0, (target - p) * 0.5)
        p = max(0.0, p - leak + blow + squeeze)
        history.append(p)
    return history


if __name__ == "__main__":
    for t, p in enumerate(simulate()):
        print(f"{t:2d}s {p:5.2f} kPa " + "#" * int(p * 10))
