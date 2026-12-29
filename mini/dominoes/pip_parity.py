"""Split a double-n set by pip-total parity and check closed forms."""


def tiles(n: int = 6):
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def parity_split(n: int = 6):
    even = [t for t in tiles(n) if sum(t) % 2 == 0]
    odd = [t for t in tiles(n) if sum(t) % 2]
    return even, odd


if __name__ == "__main__":
    even, odd = parity_split()
    assert (len(even), len(odd)) == (16, 12), (len(even), len(odd))
    assert len(even) + len(odd) == 28
    print(f"even-total tiles: {len(even)}, odd-total tiles: {len(odd)}")
    print("odd tiles:", " ".join(f"{a}|{b}" for a, b in odd))
