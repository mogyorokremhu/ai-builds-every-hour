"""Check whether a double-n set can be split into two hands with equal pip totals."""
from itertools import combinations_with_replacement


def tiles(n: int) -> list[tuple[int, int]]:
    return list(combinations_with_replacement(range(n + 1), 2))


def balanced_split(n: int):
    """Subset-sum DP: return a hand with exactly half the pips, or None."""
    ts = tiles(n)
    total = sum(a + b for a, b in ts)
    if total % 2:
        return None
    target = total // 2
    reach = {0: []}
    for t in ts:
        w = t[0] + t[1]
        for s in sorted(reach, reverse=True):
            if s + w <= target and s + w not in reach:
                reach[s + w] = reach[s] + [t]
    return reach.get(target)


if __name__ == "__main__":
    for n in range(1, 7):
        h = balanced_split(n)
        total = sum(a + b for a, b in tiles(n))
        print(f"double-{n}: total {total}, balanced split {'yes' if h else 'no'}")
        if h:
            assert sum(a + b for a, b in h) * 2 == total
    assert sum(a + b for a, b in tiles(6)) == 168
    print("ok")
