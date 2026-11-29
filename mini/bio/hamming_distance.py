"""Hamming distance and point-mutation listing between two DNA strands."""


def hamming(a: str, b: str) -> int:
    """Number of mismatching positions; strands must be equal length."""
    if len(a) != len(b):
        raise ValueError("strands must have equal length")
    return sum(x != y for x, y in zip(a, b))


def mutations(a: str, b: str) -> list[tuple[int, str, str]]:
    """List (position, from, to) for each point mutation (1-based)."""
    if len(a) != len(b):
        raise ValueError("strands must have equal length")
    return [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]


if __name__ == "__main__":
    s, t = "GAGCCTACTAACGGGAT", "CATCGTAATGACGGCCT"
    print(hamming(s, t), mutations(s, t)[:3])
    assert hamming(s, t) == 7
    assert hamming("AAA", "AAA") == 0
    assert mutations("ACG", "ATG") == [(2, "C", "T")]
