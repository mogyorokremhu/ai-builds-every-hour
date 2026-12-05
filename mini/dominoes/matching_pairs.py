"""Count tile pairs that can legally connect, and build a pip-degree table."""
from collections import Counter


def tiles(n: int = 6) -> list[tuple[int, int]]:
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def connects(x: tuple[int, int], y: tuple[int, int]) -> bool:
    return bool(set(x) & set(y))


def pip_counts(n: int = 6) -> Counter:
    c: Counter = Counter()
    for a, b in tiles(n):
        c[a] += 1
        if a != b:
            c[b] += 1
    return c


if __name__ == "__main__":
    t = tiles()
    ok = sum(connects(t[i], t[j]) for i in range(len(t)) for j in range(i + 1, len(t)))
    print("connectable pairs:", ok, "of", len(t) * (len(t) - 1) // 2)
    print("tiles per pip:", dict(sorted(pip_counts().items())))
    assert all(v == 7 for v in pip_counts().values())
