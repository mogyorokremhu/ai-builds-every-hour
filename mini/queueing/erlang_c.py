"""Erlang B / Erlang C formulas for call-centre sizing, checked by simulation."""
import heapq
import random
from math import factorial


def erlang_b(servers: int, load: float) -> float:
    b = 1.0
    for k in range(1, servers + 1):
        b = load * b / (k + load * b)
    return b


def erlang_c(servers: int, load: float) -> float:
    """Probability an arrival has to wait in M/M/c (load = lambda/mu < servers)."""
    if load >= servers:
        return 1.0
    top = load**servers / factorial(servers) * servers / (servers - load)
    return top / (sum(load**k / factorial(k) for k in range(servers)) + top)


def simulate_wait_prob(servers: int, lam: float, mu: float, n: int = 100000, seed: int = 3) -> float:
    rng = random.Random(seed)
    free = [0.0] * servers
    heapq.heapify(free)
    t = 0.0
    waited = 0
    for _ in range(n):
        t += rng.expovariate(lam)
        f = heapq.heappop(free)
        if f > t:
            waited += 1
        heapq.heappush(free, max(f, t) + rng.expovariate(mu))
    return waited / n


if __name__ == "__main__":
    c, lam, mu = 5, 4.0, 1.0
    pc, ps = erlang_c(c, lam / mu), simulate_wait_prob(c, lam, mu)
    print(f"Erlang B(5, 4) = {erlang_b(c, 4.0):.4f}")
    print(f"Erlang C: formula={pc:.4f} sim={ps:.4f}")
    assert abs(pc - ps) < 0.02
    print("ok")
