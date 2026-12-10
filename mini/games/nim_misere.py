"""Misere Nim solver: the player who takes the last object LOSES.

Strategy: play normal-Nim (xor) until every heap is size <= 1, then leave an odd
number of size-1 heaps. A brute-force check validates it on small positions.
"""
from functools import lru_cache
from itertools import product


def best_move(heaps: tuple[int, ...]):
    big = [h for h in heaps if h > 1]
    ones = sum(1 for h in heaps if h == 1)
    if not big:  # only 0/1 heaps: leave an odd number of ones
        if ones == 0:
            return None
        i = heaps.index(1)
        return (i, 1) if (ones - 1) % 2 == 1 else None
    x = 0
    for h in heaps:
        x ^= h
    if x == 0:
        return None
    for i, h in enumerate(heaps):
        t = h ^ x
        if t < h:
            new = list(heaps)
            new[i] = t
            if len([v for v in new if v > 1]) == 0:  # would leave only ones: fix parity
                if sum(new) % 2 == 0:
                    t = 1 if t == 0 else 0
            return (i, h - t)
    return None


@lru_cache(maxsize=None)
def wins(heaps: tuple[int, ...]) -> bool:
    """True if the player to move wins (brute force)."""
    if sum(heaps) == 0:
        return True  # opponent took the last object and lost
    for i, h in enumerate(heaps):
        for take in range(1, h + 1):
            new = tuple(sorted(heaps[:i] + (h - take,) + heaps[i + 1:]))
            if not wins(new):
                return True
    return False


def main() -> None:
    bad = 0
    for pos in product(range(5), repeat=3):
        pos = tuple(sorted(pos))
        if sum(pos) == 0:
            continue
        mv = best_move(pos)
        if wins(pos):
            if mv is None:
                bad += 1
                continue
            i, take = mv
            new = tuple(sorted(pos[:i] + (pos[i] - take,) + pos[i + 1:]))
            bad += wins(new)
        else:
            bad += mv is not None
    print("positions checked against brute force, mismatches:", bad)
    print("best move for (3, 4, 5):", best_move((3, 4, 5)))


if __name__ == "__main__":
    main()
