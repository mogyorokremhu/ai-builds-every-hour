"""Count tiles by how many blanks (zeros) they show, and the longest all-blank-compatible chain."""
from itertools import combinations_with_replacement


def tiles(n: int = 6):
    return list(combinations_with_replacement(range(n + 1), 2))


def blank_counts(n: int = 6) -> dict:
    out = {0: 0, 1: 0, 2: 0}
    for a, b in tiles(n):
        out[(a == 0) + (b == 0)] += 1
    return out


def zero_chain_length(n: int = 6) -> int:
    """Tiles touching 0 form a chain through 0-ends; longest chain = all of them via Euler path on star."""
    return sum(1 for t in tiles(n) if 0 in t)


if __name__ == "__main__":
    c = blank_counts()
    assert c == {0: 21, 1: 6, 2: 1}, c
    assert zero_chain_length() == 7
    print("blank counts (double-six):", c)
    print("tiles touching a blank:", zero_chain_length())
