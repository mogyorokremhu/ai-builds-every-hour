"""Longest chain of dominoes (matching ends) via backtracking."""


def domino_set(n: int = 6) -> list[tuple[int, int]]:
    """All tiles (a, b) with 0 <= a <= b <= n."""
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def longest_chain(tiles: list[tuple[int, int]]) -> list[tuple[int, int]]:
    best: list[tuple[int, int]] = []

    def go(end: int | None, used: list[bool], chain: list[tuple[int, int]]) -> None:
        nonlocal best
        if len(chain) > len(best):
            best = chain[:]
        for i, (a, b) in enumerate(tiles):
            if used[i]:
                continue
            for x, y in ((a, b), (b, a)):
                if end is None or x == end:
                    used[i] = True
                    chain.append((x, y))
                    go(y, used, chain)
                    chain.pop()
                    used[i] = False

    go(None, [False] * len(tiles), [])
    return best


if __name__ == "__main__":
    c = longest_chain(domino_set(3))
    print(" ".join(f"[{a}|{b}]" for a, b in c), len(c))
    assert len(c) == 9  # 4 odd-degree numbers, so one tile must be dropped
    assert all(c[i][1] == c[i + 1][0] for i in range(len(c) - 1))
    assert len(longest_chain([(0, 1), (2, 3)])) == 1
    print("ok")
