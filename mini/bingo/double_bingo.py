"""Probability a single card holds two completed lines at the same time by ball N (Monte Carlo)."""
import random

LINES = ([[(r, c) for c in range(5)] for r in range(5)]
         + [[(r, c) for r in range(5)] for c in range(5)]
         + [[(i, i) for i in range(5)], [(i, 4 - i) for i in range(5)]])


def lines_done(marked: set[tuple[int, int]]) -> int:
    return sum(all(cell in marked for cell in line) for line in LINES)


def trial(n_balls: int, rng: random.Random) -> int:
    cols = [rng.sample(range(c * 15 + 1, c * 15 + 16), 5) for c in range(5)]
    cols[2][2] = 0  # free centre
    drawn = set(rng.sample(range(1, 76), n_balls)) | {0}
    marked = {(r, c) for c in range(5) for r in range(5) if cols[c][r] in drawn}
    return lines_done(marked)


def p_two_lines(n_balls: int, trials: int = 20000, seed: int = 3) -> float:
    rng = random.Random(seed)
    return sum(trial(n_balls, rng) >= 2 for _ in range(trials)) / trials


if __name__ == "__main__":
    assert lines_done({(0, c) for c in range(5)}) == 1
    assert lines_done({(r, c) for r in range(5) for c in range(5)}) == 12
    for n in (30, 40, 50, 60):
        print(f"{n} balls: P(2+ lines) = {p_two_lines(n):.3f}")
