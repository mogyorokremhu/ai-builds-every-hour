"""Count beads moved: compare cost of showing numbers on soroban (1/4) vs suanpan (2/5) layouts."""


def soroban_beads(d: int) -> int:
    return (1 if d >= 5 else 0) + d % 5


def suanpan_beads(d: int) -> int:
    """Chinese suanpan: 2 heaven beads (5 each), 5 earth beads; use fewest beads."""
    return min(((d - 5 * h) if 0 <= d - 5 * h <= 5 else 99) + h for h in range(3))


def cost(n: int, f) -> int:
    return sum(f(int(c)) for c in str(n))


if __name__ == "__main__":
    assert [soroban_beads(d) for d in range(10)] == [0, 1, 2, 3, 4, 1, 2, 3, 4, 5]
    assert suanpan_beads(9) == 5 and suanpan_beads(5) == 1 and suanpan_beads(0) == 0
    for n in (1999, 123456, 5555):
        print(n, cost(n, soroban_beads), cost(n, suanpan_beads))
    print("ok")
