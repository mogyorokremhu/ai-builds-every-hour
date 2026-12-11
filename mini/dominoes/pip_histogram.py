"""Pip-total histogram for a double-n domino set, with a text bar chart."""
from collections import Counter


def tiles(n: int = 6):
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def histogram(n: int = 6) -> Counter:
    return Counter(a + b for a, b in tiles(n))


def render(h: Counter, width: int = 30) -> str:
    top = max(h.values())
    return "\n".join(f"{k:>3} | {'#' * round(width * h[k] / top):<{width}} {h[k]}" for k in sorted(h))


if __name__ == "__main__":
    h = histogram(6)
    print(render(h))
    assert sum(h.values()) == 28
    assert sum(k * v for k, v in h.items()) == 168  # (n+1)(n+2)/2 tiles * n pips avg
    assert max(h, key=h.get) == 6 and h[0] == 1 and h[12] == 1
    for n in (3, 9, 12):
        assert sum(histogram(n).values()) == (n + 1) * (n + 2) // 2
    print("ok")
