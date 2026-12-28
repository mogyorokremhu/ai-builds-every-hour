"""Count how many balls of each letter (B I N G O) a card needs and how a draw covers them."""
import random

LETTERS = "BINGO"


def letter_counts(draw: list[int]) -> dict[str, int]:
    out = {c: 0 for c in LETTERS}
    for b in draw:
        out[LETTERS[(b - 1) // 15]] += 1
    return out


def imbalance(draw: list[int]) -> float:
    """Max minus min letter count divided by draw length (0 = perfectly even)."""
    c = letter_counts(draw).values()
    return (max(c) - min(c)) / len(draw)


if __name__ == "__main__":
    assert letter_counts([1, 16, 31, 46, 61]) == {c: 1 for c in LETTERS}
    assert imbalance([1, 16, 31, 46, 61]) == 0
    rng = random.Random(7)
    draw = rng.sample(range(1, 76), 40)
    print(letter_counts(draw), f"imbalance {imbalance(draw):.2f}")
