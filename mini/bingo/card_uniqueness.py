"""Count distinct bingo cards: how many B-I-N-G-O cards exist and the birthday-collision odds."""
from math import comb, exp, perm


def total_cards() -> int:
    """Four 5-number columns (ordered) and a 4-number N column (free centre)."""
    return perm(15, 5) ** 4 * perm(15, 4)


def collision_probability(cards: int) -> float:
    """Birthday approximation of two identical cards among `cards` random cards."""
    return 1 - exp(-cards * (cards - 1) / (2 * total_cards()))


if __name__ == "__main__":
    print(f"distinct cards: {total_cards():,}")
    for n in (1_000, 1_000_000, 1_000_000_000):
        print(f"{n:>13,} cards -> collision {collision_probability(n):.2e}")
    assert total_cards() == 360360 ** 4 * 32760
    assert comb(15, 5) * 120 == perm(15, 5)
    print("ok")
