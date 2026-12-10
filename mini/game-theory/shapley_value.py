"""Shapley values for a cooperative game: average marginal contribution over all join orders."""
from itertools import permutations


def shapley(players: list[str], v) -> dict[str, float]:
    """``v`` maps a frozenset of players to the coalition's worth."""
    total = {p: 0.0 for p in players}
    orders = list(permutations(players))
    for order in orders:
        seen: frozenset[str] = frozenset()
        for p in order:
            total[p] += v(seen | {p}) - v(seen)
            seen = seen | {p}
    return {p: t / len(orders) for p, t in total.items()}


def glove_game(coalition: frozenset[str]) -> float:
    """L has a left glove; R1 and R2 each have a right glove. A pair is worth 1."""
    return float(min("L" in coalition, ("R1" in coalition) + ("R2" in coalition)))


def main() -> None:
    sh = shapley(["L", "R1", "R2"], glove_game)
    for p, x in sh.items():
        print(f"{p}: {x:.3f}")
    print("Efficiency check (sum = grand coalition worth):", round(sum(sh.values()), 6))


if __name__ == "__main__":
    main()
