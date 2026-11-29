"""Single-elimination bracket with standard seeding and byes; simulated by seed strength."""
import random


def seed_order(size: int) -> list[int]:
    """Standard bracket order for a power-of-two size (1 meets size, etc.)."""
    order = [1]
    while len(order) < size:
        m = len(order) * 2 + 1
        order = [x for s in order for x in (s, m - s)]
    return order


def bracket(n: int) -> list[tuple[int, int | None]]:
    size = 1
    while size < n:
        size *= 2
    o = seed_order(size)
    return [(o[i], o[i + 1] if o[i + 1] <= n else None) for i in range(0, size, 2)]


def play(n: int, rng: random.Random) -> int:
    """Simulate; seed k has strength n-k+1. Returns the champion's seed."""
    pairs = bracket(n)
    cur = [a if b is None else _match(a, b, n, rng) for a, b in pairs]
    while len(cur) > 1:
        cur = [_match(cur[i], cur[i + 1], n, rng) for i in range(0, len(cur), 2)]
    return cur[0]


def _match(a: int, b: int, n: int, rng: random.Random) -> int:
    sa, sb = n - a + 1, n - b + 1
    return a if rng.random() < sa / (sa + sb) else b


if __name__ == "__main__":
    print("Bracket for 6:", bracket(6))
    rng = random.Random(1)
    wins = {}
    for _ in range(2000):
        w = play(8, rng)
        wins[w] = wins.get(w, 0) + 1
    for s in sorted(wins):
        print(f"seed {s}: {wins[s] / 20:.1f}% titles")
