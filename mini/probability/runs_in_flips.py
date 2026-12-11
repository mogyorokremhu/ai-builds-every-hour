"""Longest run of heads in n fair flips: exact DP vs. simulation (about log2 n)."""
import math
import random


def p_run_at_least(n: int, k: int) -> float:
    """P(some run of >= k heads in n flips), via DP over the current run length."""
    state = [0.0] * k
    state[0] = 1.0
    hit = 0.0
    for _ in range(n):
        nxt = [0.0] * k
        for r, p in enumerate(state):
            if p == 0.0:
                continue
            nxt[0] += p / 2          # tails resets the run
            if r + 1 == k:
                hit += p / 2         # heads completes a run of k
            else:
                nxt[r + 1] += p / 2
        state = nxt
    return hit


def simulate(n: int, k: int, trials: int = 20000, seed: int = 5) -> float:
    rng = random.Random(seed)
    count = 0
    for _ in range(trials):
        run = best = 0
        for _ in range(n):
            run = run + 1 if rng.random() < 0.5 else 0
            best = max(best, run)
        count += best >= k
    return count / trials


if __name__ == "__main__":
    n = 100
    for k in (4, 6, 8):
        print(f"n={n} k={k} exact={p_run_at_least(n, k):.4f} simulated={simulate(n, k):.4f}")
    assert abs(p_run_at_least(2, 2) - 0.25) < 1e-12
    assert abs(p_run_at_least(n, 6) - simulate(n, 6)) < 0.02
    print(f"typical longest run ~ log2(n) = {math.log2(n):.1f}")
    print("ok")
