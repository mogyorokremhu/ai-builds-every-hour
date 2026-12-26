"""Bead symmetry: how mirror-like a rod pattern is, and which numbers look the same upside down."""
from __future__ import annotations

# heaven bead (0/1) + earth beads (0-4) per digit
def pattern(digit: int) -> tuple[int, int]:
    return (1 if digit >= 5 else 0, digit % 5)


def column_art(number: int) -> str:
    """Three-line picture: heaven row, bar, earth row of '#' beads, one column per rod."""
    pats = [pattern(int(c)) for c in str(number)]
    heaven = "".join("#" if h else "." for h, _ in pats)
    earth = "".join(str(e) for _, e in pats)
    return f"{heaven}\n{'-' * len(pats)}\n{earth}"


def mirror_score(number: int) -> float:
    """Fraction of rods whose (heaven, earth) pattern equals that of the rod across the middle."""
    pats = [pattern(int(c)) for c in str(number)]
    n = len(pats)
    same = sum(1 for i in range(n) if pats[i] == pats[n - 1 - i])
    return same / n


def same_pattern_digits(number: int) -> bool:
    """True when every rod has the same bead pattern (like 3333 or 5050 is not)."""
    return len({pattern(int(c)) for c in str(number)}) == 1


if __name__ == "__main__":
    assert mirror_score(12321) == 1.0
    assert mirror_score(1234) == 0.0
    assert mirror_score(1) == 1.0
    assert same_pattern_digits(3333) and not same_pattern_digits(3638)
    assert column_art(61) == "#.\n--\n11"
    print(column_art(70519))
    print(f"mirror score of 70519: {mirror_score(70519):.2f}")
    print("ok")
