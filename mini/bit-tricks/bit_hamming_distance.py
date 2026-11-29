"""Hamming distance and weight tricks: pairwise distance, nearest neighbour, ball enumeration."""
from itertools import combinations


def hamming(a: int, b: int) -> int:
    """Number of differing bits between a and b."""
    return bin(a ^ b).count("1")


def nearest(x: int, words: list[int]) -> int:
    """Return the word closest to x in Hamming distance (first on ties)."""
    return min(words, key=lambda w: hamming(x, w))


def ball(x: int, nbits: int, radius: int) -> list[int]:
    """All values within `radius` bit flips of x, sorted."""
    out = {x}
    for r in range(1, radius + 1):
        for idxs in combinations(range(nbits), r):
            m = 0
            for i in idxs:
                m |= 1 << i
            out.add(x ^ m)
    return sorted(out)


def min_distance(words: list[int]) -> int:
    """Minimum pairwise Hamming distance of a code."""
    return min(hamming(a, b) for a, b in combinations(words, 2))


if __name__ == "__main__":
    assert hamming(0b1011, 0b0110) == 3
    assert nearest(0b1000, [0b0111, 0b1110, 0b1001]) == 0b1001
    assert len(ball(0, 8, 2)) == 1 + 8 + 28
    code = [0b00000, 0b01111, 0b10101, 0b11010]
    print("min distance of code:", min_distance(code))
    print("ball(0b101, 3, 1):", [format(v, "03b") for v in ball(0b101, 3, 1)])
    print("ok")
