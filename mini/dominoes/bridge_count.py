"""Count tiles that can legally follow a given open end, and brute-force 2-tile chains."""
from itertools import permutations


def tileset(n: int):
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def playable(end: int, n: int = 6) -> int:
    return sum(end in t for t in tileset(n))


def chains2(n: int) -> int:
    """Ordered pairs of distinct tiles that connect (some orientation)."""
    c = 0
    for t, u in permutations(tileset(n), 2):
        if set(t) & set(u):
            c += 1
    return c


if __name__ == "__main__":
    assert all(playable(e) == 7 for e in range(7))
    print("tiles playable on any end (double-six):", playable(3))
    print("connectable ordered pairs:", chains2(6))
    assert chains2(1) == 4  # (0,0) and (1,1) share nothing
    print("ok")
