"""M/M/1 queue discrete-event simulation vs. theory."""
import random


def simulate(lam: float, mu: float, n: int = 200000, seed: int = 1) -> dict:
    """Simulate n customers through a single FIFO server; return mean wait/system time."""
    rng = random.Random(seed)
    t_arr = 0.0
    free_at = 0.0
    tot_wait = tot_sys = 0.0
    for _ in range(n):
        t_arr += rng.expovariate(lam)
        start = max(t_arr, free_at)
        free_at = start + rng.expovariate(mu)
        tot_wait += start - t_arr
        tot_sys += free_at - t_arr
    return {"Wq": tot_wait / n, "W": tot_sys / n}


def theory(lam: float, mu: float) -> dict:
    rho = lam / mu
    return {"Wq": rho / (mu - lam), "W": 1 / (mu - lam)}


if __name__ == "__main__":
    lam, mu = 0.8, 1.0
    s, t = simulate(lam, mu), theory(lam, mu)
    for k in ("Wq", "W"):
        print(f"{k}: sim={s[k]:.3f} theory={t[k]:.3f}")
        assert abs(s[k] - t[k]) / t[k] < 0.1, k
    print("ok")
