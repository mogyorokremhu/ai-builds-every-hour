"""Lumpability: check whether a partition of states gives a valid lumped Markov chain."""


def is_lumpable(P: list[list[float]], blocks: list[list[int]], tol: float = 1e-9) -> bool:
    """Strong lumpability: every state in a block has the same total probability into each block."""
    for a in blocks:
        for b in blocks:
            sums = [sum(P[i][j] for j in b) for i in a]
            if max(sums) - min(sums) > tol:
                return False
    return True


def lump(P: list[list[float]], blocks: list[list[int]]) -> list[list[float]]:
    """Return the lumped matrix (assumes the partition is lumpable)."""
    return [[sum(P[a[0]][j] for j in b) for b in blocks] for a in blocks]


if __name__ == "__main__":
    P = [[0.1, 0.2, 0.7], [0.2, 0.1, 0.7], [0.5, 0.25, 0.25]]
    for blocks in ([[0, 1], [2]], [[0, 2], [1]]):
        ok = is_lumpable(P, blocks)
        print(blocks, "lumpable" if ok else "not lumpable", lump(P, blocks) if ok else "")
