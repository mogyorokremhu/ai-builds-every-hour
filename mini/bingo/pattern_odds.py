"""Monte Carlo odds for special bingo patterns (four corners, X, postage stamp) by ball N."""
import random

PATTERNS = {
    "four corners": [(0, 0), (0, 4), (4, 0), (4, 4)],
    "X": [(i, i) for i in range(5)] + [(i, 4 - i) for i in range(5) if i != 2],
    "postage stamp": [(0, 0), (0, 1), (1, 0), (1, 1)],
}


def completion_ball(cells: int, rng: random.Random) -> int:
    """Ball count at which `cells` specific numbers (free centre excluded) have all been called."""
    order = list(range(75))
    rng.shuffle(order)
    return max(order.index(i) for i in range(cells)) + 1 if cells else 0


def median_ball(pattern: str, trials: int = 3000, seed: int = 1) -> int:
    rng = random.Random(seed)
    cells = [c for c in PATTERNS[pattern] if c != (2, 2)]
    results = sorted(completion_ball(len(cells), rng) for _ in range(trials))
    return results[trials // 2]


if __name__ == "__main__":
    for name in PATTERNS:
        print(f"{name:>14}: median ball {median_ball(name)}")
    assert median_ball("four corners") < median_ball("X")
    print("ok")
