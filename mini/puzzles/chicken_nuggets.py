"""Chicken McNugget problem: largest amount not buildable from given pack sizes."""


def unreachable(packs: list[int], limit: int = 200) -> list[int]:
    """All amounts up to limit that cannot be made from the packs (DP)."""
    ok = [True] + [False] * limit
    for n in range(1, limit + 1):
        ok[n] = any(n >= p and ok[n - p] for p in packs)
    return [n for n in range(limit + 1) if not ok[n]]


def frobenius_two(a: int, b: int) -> int:
    """Closed form for two coprime pack sizes: ab - a - b."""
    return a * b - a - b


if __name__ == "__main__":
    bad = unreachable([6, 9, 20])
    print("6,9,20 -> largest impossible:", bad[-1], "impossible:", bad)
    assert bad[-1] == 43
    assert unreachable([5, 7])[-1] == frobenius_two(5, 7) == 23
    print("closed form for two sizes verified")
