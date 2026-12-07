"""Efron's nontransitive dice: A beats B beats C beats D beats A, each 2/3 of the time."""
from fractions import Fraction
from itertools import product

DICE = {
    "A": (4, 4, 4, 4, 0, 0),
    "B": (3, 3, 3, 3, 3, 3),
    "C": (6, 6, 2, 2, 2, 2),
    "D": (5, 5, 5, 1, 1, 1),
}


def p_beats(x: tuple[int, ...], y: tuple[int, ...]) -> Fraction:
    """Exact probability that a roll of x is strictly greater than a roll of y."""
    wins = sum(a > b for a, b in product(x, y))
    return Fraction(wins, len(x) * len(y))


def main() -> None:
    names = list(DICE)
    for i, n in enumerate(names):
        m = names[(i + 1) % len(names)]
        p = p_beats(DICE[n], DICE[m])
        print(f"{n} beats {m}: {p} = {float(p):.3f}")


if __name__ == "__main__":
    main()
