"""Generate and print a 75-ball bingo card (B-I-N-G-O columns, free centre)."""
import random

COLUMNS = {"B": (1, 15), "I": (16, 30), "N": (31, 45), "G": (46, 60), "O": (61, 75)}


def make_card(rng: random.Random) -> list[list[int | None]]:
    """Return a 5x5 card as rows; the centre is None (free space)."""
    cols = [rng.sample(range(lo, hi + 1), 5) for lo, hi in COLUMNS.values()]
    card = [[cols[c][r] for c in range(5)] for r in range(5)]
    card[2][2] = None
    return card


def render(card: list[list[int | None]]) -> str:
    lines = ["  ".join(f"{l:>2}" for l in COLUMNS)]
    for row in card:
        lines.append("  ".join(" *" if v is None else f"{v:>2}" for v in row))
    return "\n".join(lines)


if __name__ == "__main__":
    rng = random.Random(7)
    card = make_card(rng)
    print(render(card))
    for c, (lo, hi) in enumerate(COLUMNS.values()):
        col = [card[r][c] for r in range(5) if card[r][c] is not None]
        assert len(set(col)) == len(col) and all(lo <= v <= hi for v in col)
    assert card[2][2] is None
    print("ok")
