"""Chance of a bingo line: probability a given line is complete after n balls are called."""
from math import comb


def line_probability(balls_called: int, line_size: int = 5, pool: int = 75) -> float:
    """P(all `line_size` specific numbers are among the first `balls_called` balls)."""
    if balls_called < line_size:
        return 0.0
    return comb(pool - line_size, balls_called - line_size) / comb(pool, balls_called)


if __name__ == "__main__":
    for n in (10, 20, 30, 40, 50):
        print(f"{n:>2} balls: {line_probability(n):.4%}")
    assert line_probability(75) == 1.0 and line_probability(4) == 0.0
    assert line_probability(30) > line_probability(20)
    print("ok")
