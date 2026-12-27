"""Monte Carlo playoff odds: simulate the remaining games by team strength (win prob)."""
import random


def odds(wins: dict[str, int], remaining: dict[str, int], p: dict[str, float],
         spots: int = 2, trials: int = 4000, seed: int = 1) -> dict[str, float]:
    rng = random.Random(seed)
    made = {t: 0 for t in wins}
    for _ in range(trials):
        final = {t: wins[t] + sum(rng.random() < p[t] for _ in range(remaining[t])) for t in wins}
        order = sorted(final, key=lambda t: (-final[t], rng.random()))
        for t in order[:spots]:
            made[t] += 1
    return {t: made[t] / trials for t in wins}


if __name__ == "__main__":
    w = {"A": 50, "B": 48, "C": 47, "D": 40}
    r = {t: 20 for t in w}
    pr = {"A": 0.55, "B": 0.5, "C": 0.6, "D": 0.45}
    for t, o in odds(w, r, pr).items():
        print(f"{t}: {o:.1%}")
