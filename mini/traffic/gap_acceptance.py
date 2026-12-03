"""Gap acceptance at a priority junction: Poisson arrivals, expected wait for a usable gap."""
import math
import random


def expected_wait(flow_veh_h: float, critical_gap: float = 4.0) -> float:
    """Adams' mean delay (s) before a gap >= critical_gap: (e^(qT) - 1 - qT) / q."""
    q = flow_veh_h / 3600
    return (math.exp(q * critical_gap) - 1 - q * critical_gap) / q


def simulate(flow_veh_h: float, critical_gap: float = 4.0, trials: int = 5000, seed: int = 3) -> float:
    rng = random.Random(seed)
    q = flow_veh_h / 3600
    total = 0.0
    for _ in range(trials):
        wait = 0.0
        while True:
            h = rng.expovariate(q)
            if h >= critical_gap:
                break
            wait += h
        total += wait
    return total / trials


if __name__ == "__main__":
    for f in (200, 400, 600, 800):
        print(f"{f} veh/h: Adams {expected_wait(f):5.1f}s  simulated {simulate(f):5.1f}s")
