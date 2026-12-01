"""Perfect (faro) shuffles: how many it takes to restore a deck."""


def out_shuffle(deck: list) -> list:
    """Interleave halves keeping the top card on top."""
    h = len(deck) // 2
    return [c for pair in zip(deck[:h], deck[h:]) for c in pair]


def in_shuffle(deck: list) -> list:
    """Interleave halves with the top card moving to second position."""
    h = len(deck) // 2
    return [c for pair in zip(deck[h:], deck[:h]) for c in pair]


def order(shuffle, n: int) -> int:
    start = list(range(n))
    d, k = shuffle(start), 1
    while d != start:
        d, k = shuffle(d), k + 1
    return k


if __name__ == "__main__":
    for n in (8, 10, 20, 52):
        print(f"{n:>3} cards: out-shuffle order {order(out_shuffle, n):>2}, in-shuffle order {order(in_shuffle, n):>2}")
