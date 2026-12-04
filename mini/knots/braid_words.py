"""Braid words: permutation, writhe and cycle count of a braid.

A braid word is a list of nonzero ints; +i / -i is the generator sigma_i
(positive / negative crossing between strands i and i+1).
"""
import sys


def permutation(word: list[int], n: int) -> list[int]:
    """Return where each strand ends up after applying the braid."""
    pos = list(range(n))  # pos[k] = strand currently at position k
    for g in word:
        i = abs(g) - 1
        pos[i], pos[i + 1] = pos[i + 1], pos[i]
    perm = [0] * n
    for position, strand in enumerate(pos):
        perm[strand] = position
    return perm


def writhe(word: list[int]) -> int:
    """Sum of crossing signs."""
    return sum(1 if g > 0 else -1 for g in word)


def closure_components(word: list[int], n: int) -> int:
    """Number of link components of the closed braid (cycles of the permutation)."""
    perm = permutation(word, n)
    seen, cycles = set(), 0
    for s in range(n):
        if s not in seen:
            cycles += 1
            while s not in seen:
                seen.add(s)
                s = perm[s]
    return cycles


if __name__ == "__main__":
    examples = {"trefoil": ([1, 1, 1], 2), "figure-eight": ([1, -2, 1, -2], 3), "Hopf link": ([1, 1], 2)}
    for name, (w, n) in examples.items():
        print(f"{name:13} word={w} perm={permutation(w, n)} writhe={writhe(w)} "
              f"components={closure_components(w, n)}")
    if len(sys.argv) > 2:
        w = [int(x) for x in sys.argv[2:]]
        print(permutation(w, int(sys.argv[1])))
