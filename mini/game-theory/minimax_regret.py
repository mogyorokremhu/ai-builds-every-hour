"""Minimax-regret choice for a decision under uncertainty, compared with maximin and expected value."""
PAYOFFS = {  # action -> payoff in each of three states of the world
    "bond": [3, 3, 3],
    "stock": [10, 2, -4],
    "gold": [0, 6, 5],
}


def regrets() -> dict[str, list[int]]:
    best = [max(v[s] for v in PAYOFFS.values()) for s in range(3)]
    return {a: [best[s] - v[s] for s in range(3)] for a, v in PAYOFFS.items()}


if __name__ == "__main__":
    r = regrets()
    print("regret table:", r)
    print("minimax regret:", min(r, key=lambda a: max(r[a])))
    print("maximin:", max(PAYOFFS, key=lambda a: min(PAYOFFS[a])))
    print("max expected (uniform):", max(PAYOFFS, key=lambda a: sum(PAYOFFS[a])))
