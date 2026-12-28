"""How often does a bingo draw contain a run of consecutive balls from the same letter column?"""
import random


def column(ball: int) -> int:
    return (ball - 1) // 15


def longest_streak(draw: list[int]) -> int:
    best = run = 1
    for a, b in zip(draw, draw[1:]):
        run = run + 1 if column(a) == column(b) else 1
        best = max(best, run)
    return best


def simulate(n_balls: int = 30, trials: int = 20000, seed: int = 1) -> dict[int, float]:
    rng = random.Random(seed)
    counts: dict[int, int] = {}
    for _ in range(trials):
        s = longest_streak(rng.sample(range(1, 76), n_balls))
        counts[s] = counts.get(s, 0) + 1
    return {k: counts[k] / trials for k in sorted(counts)}


if __name__ == "__main__":
    assert longest_streak([1, 2, 3, 20]) == 3
    assert longest_streak([1, 16, 31]) == 1
    res = simulate()
    assert abs(sum(res.values()) - 1) < 1e-9
    for k, p in res.items():
        print(f"longest same-letter streak {k}: {p:.3f}")
