"""M/M/1/K: a finite waiting room blocks arrivals; blocking probability vs. closed form."""
import random


def theory(rho: float, k: int) -> float:
    if abs(rho - 1) < 1e-12:
        return 1 / (k + 1)
    return (1 - rho) * rho**k / (1 - rho ** (k + 1))


def simulate(rho: float, k: int, n: int = 300_000, seed: int = 11) -> float:
    rng = random.Random(seed)
    t, blocked = 0.0, 0
    departures: list[float] = []  # completion times of customers in system, in order
    for _ in range(n):
        t += rng.expovariate(rho)
        departures = [d for d in departures if d > t]
        if len(departures) >= k:
            blocked += 1
            continue
        start = departures[-1] if departures else t
        departures.append(start + rng.expovariate(1.0))
    return blocked / n


if __name__ == "__main__":
    for rho, k in ((0.5, 3), (0.9, 5), (1.2, 4)):
        sim, th = simulate(rho, k), theory(rho, k)
        print(f"rho={rho} K={k}: simulated {sim:.4f}  theory {th:.4f}")
        assert abs(sim - th) < 0.01
    print("ok: blocking matches M/M/1/K")
