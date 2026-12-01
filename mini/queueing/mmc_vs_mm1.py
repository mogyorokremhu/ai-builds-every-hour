"""Compare one fast server (M/M/1, rate c*mu) with c slow servers (M/M/c): total time in system."""
import heapq
import random


def avg_sojourn(servers: int, lam: float, mu: float, n: int = 60000, seed: int = 11) -> float:
    rng = random.Random(seed)
    free = [0.0] * servers
    heapq.heapify(free)
    t = total = 0.0
    for _ in range(n):
        t += rng.expovariate(lam)
        f = heapq.heappop(free)
        start = max(t, f)
        total += start - t
        svc = rng.expovariate(mu)
        total += svc
        heapq.heappush(free, start + svc)
    return total / n


if __name__ == "__main__":
    lam, mu, c = 1.6, 1.0, 2
    fast = avg_sojourn(1, lam, c * mu)
    pooled = avg_sojourn(c, lam, mu)
    print(f"1 fast server: W={fast:.3f}   {c} slow servers: W={pooled:.3f}")
    assert fast < pooled, "a single fast server should wait less in the system"
    print("ok")
