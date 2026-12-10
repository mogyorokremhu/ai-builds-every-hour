"""M/G/1 queue: Pollaczek-Khinchine mean wait vs. simulation for three service-time laws."""
import random


def pk_wait(lam: float, mean_s: float, var_s: float) -> float:
    """Mean time in queue Wq = lam*E[S^2] / (2(1-rho))."""
    rho = lam * mean_s
    return lam * (var_s + mean_s ** 2) / (2 * (1 - rho))


def simulate(lam: float, sampler, n: int = 200_000, seed: int = 1) -> float:
    rng = random.Random(seed)
    t_arr = free_at = total = 0.0
    for _ in range(n):
        t_arr += rng.expovariate(lam)
        start = max(t_arr, free_at)
        total += start - t_arr
        free_at = start + sampler(rng)
    return total / n


if __name__ == "__main__":
    lam = 0.8
    laws = {
        "deterministic (var 0)": (lambda r: 1.0, 1.0, 0.0),
        "exponential (var 1)": (lambda r: r.expovariate(1.0), 1.0, 1.0),
        "uniform 0..2 (var 1/3)": (lambda r: r.uniform(0, 2), 1.0, 1 / 3),
    }
    for name, (s, m, v) in laws.items():
        theory, sim = pk_wait(lam, m, v), simulate(lam, s)
        print(f"{name:24} theory {theory:6.3f}  sim {sim:6.3f}")
        assert abs(theory - sim) / theory < 0.08, name
    print("ok: variance in service time drives waiting")
