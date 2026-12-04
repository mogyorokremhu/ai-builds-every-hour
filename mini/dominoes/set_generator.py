"""Generate a double-n domino set, pip counts, and render tiles."""


def domino_set(n: int = 6) -> list[tuple[int, int]]:
    """All tiles (a, b) with 0 <= a <= b <= n."""
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def total_pips(tiles: list[tuple[int, int]]) -> int:
    return sum(a + b for a, b in tiles)


def render(tiles: list[tuple[int, int]]) -> str:
    return " ".join(f"[{a}|{b}]" for a, b in tiles)


if __name__ == "__main__":
    s = domino_set(6)
    print(render(s))
    assert len(s) == 28 and total_pips(s) == 168
    for n in range(10):  # tiles = (n+1)(n+2)/2
        assert len(domino_set(n)) == (n + 1) * (n + 2) // 2
    print("double-six: 28 tiles, 168 pips - ok")
