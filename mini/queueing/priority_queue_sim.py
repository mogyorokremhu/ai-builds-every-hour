"""Non-preemptive priority M/M/1: high-priority class waits less than low."""
import heapq
import random


def simulate(lam_hi: float, lam_lo: float, mu: float, n: int = 100000, seed: int = 5):
    rng = random.Random(seed)
    arrivals = []
    for cls, lam in ((0, lam_hi), (1, lam_lo)):
        t = 0.0
        for _ in range(n):
            t += rng.expovariate(lam)
            arrivals.append((t, cls))
    arrivals.sort()
    waits = {0: [], 1: []}
    pending: list = []
    now = 0.0
    i = 0
    total = len(arrivals)
    horizon = arrivals[n][0]  # ignore tail where one class has run out
    while i < total or pending:
        if not pending and arrivals[i][0] > now:
            now = arrivals[i][0]
        while i < total and arrivals[i][0] <= now:
            heapq.heappush(pending, (arrivals[i][1], arrivals[i][0]))
            i += 1
        cls, at = heapq.heappop(pending)
        if at < horizon:
            waits[cls].append(now - at)
        now += rng.expovariate(mu)
    return {c: sum(w) / len(w) for c, w in waits.items()}


if __name__ == "__main__":
    r = simulate(0.3, 0.5, 1.0)
    print(f"high-priority mean wait: {r[0]:.3f}")
    print(f"low-priority  mean wait: {r[1]:.3f}")
    assert r[0] < r[1]
    print("ok")
