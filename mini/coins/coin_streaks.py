"""Longest run of heads in n fair flips: simulation vs. exact DP."""
import random


def exact_prob_run_at_least(n: int, k: int) -> float:
    """P(longest head run >= k) in n flips, via DP over current run length."""
    state = [0.0] * k  # state[r] = prob current run is r with no k-run yet
    state[0] = 1.0
    done = 0.0
    for _ in range(n):
        new = [0.0] * k
        for r, p in enumerate(state):
            new[0] += p / 2
            if r + 1 == k:
                done += p / 2
            else:
                new[r + 1] += p / 2
        state = new
    return done


def simulate(n: int, k: int, trials: int = 20000, seed: int = 1) -> float:
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        run = best = 0
        for _ in range(n):
            run = run + 1 if rng.random() < 0.5 else 0
            best = max(best, run)
        hits += best >= k
    return hits / trials


if __name__ == "__main__":
    assert abs(exact_prob_run_at_least(2, 2) - 0.25) < 1e-12
    assert abs(exact_prob_run_at_least(3, 2) - 0.375) < 1e-12
    for k in (5, 6, 7):
        print(f"100 flips, run>={k}: exact {exact_prob_run_at_least(100, k):.4f} sim {simulate(100, k):.4f}")
