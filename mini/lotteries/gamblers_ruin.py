"""Gambler's ruin: how long does a bankroll last buying tickets at a given return rate?"""
import random


def simulate(bankroll: float, ticket: float, win_prob: float, prize: float, max_draws: int = 10000, seed: int = 1) -> int:
    """Draws survived before the bankroll can no longer buy a ticket (capped at max_draws)."""
    rng = random.Random(seed)
    for draw in range(max_draws):
        if bankroll < ticket:
            return draw
        bankroll -= ticket
        if rng.random() < win_prob:
            bankroll += prize
    return max_draws


def median_survival(trials: int = 501, **kw) -> int:
    runs = sorted(simulate(seed=i, **kw) for i in range(trials))
    return runs[len(runs) // 2]


if __name__ == "__main__":
    # scratch-card style game: 1 in 5 wins 3.0, ticket 2.0 -> return 30%
    print("median draws survived:", median_survival(bankroll=100, ticket=2, win_prob=0.2, prize=3))
    print("fair game (return 100%):", median_survival(bankroll=100, ticket=2, win_prob=0.2, prize=10))
