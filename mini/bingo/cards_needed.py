"""How many cards does a hall need so that someone has a line by ball N? (Monte Carlo)"""
import random

LINES = [[(r, c) for c in range(5)] for r in range(5)] + [[(r, c) for r in range(5)] for c in range(5)] \
    + [[(i, i) for i in range(5)], [(i, 4 - i) for i in range(5)]]


def has_line(card, called: set[int]) -> bool:
    return any(all(card[r][c] is None or card[r][c] in called for r, c in line) for line in LINES)


def make_card(rng):
    cols = [rng.sample(range(15 * i + 1, 15 * i + 16), 5) for i in range(5)]
    card = [[cols[c][r] for c in range(5)] for r in range(5)]
    card[2][2] = None
    return card


def win_rate(cards: int, balls: int, trials: int, rng: random.Random) -> float:
    wins = 0
    for _ in range(trials):
        called = set(rng.sample(range(1, 76), balls))
        wins += any(has_line(make_card(rng), called) for _ in range(cards))
    return wins / trials


if __name__ == "__main__":
    rng = random.Random(11)
    one, many = win_rate(1, 30, 400, rng), win_rate(30, 30, 400, rng)
    print(f"1 card by ball 30: {one:.1%};  30 cards: {many:.1%}")
    assert many > one
    print("ok")
