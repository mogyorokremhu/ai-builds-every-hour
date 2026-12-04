"""Count distinct rhythms up to rotation (binary necklaces) and list canonical forms."""
from itertools import product


def canon(bits: tuple[int, ...]) -> tuple[int, ...]:
    return min(bits[i:] + bits[:i] for i in range(len(bits)))


def necklaces(n: int, k: int | None = None) -> list[tuple[int, ...]]:
    seen = {canon(b) for b in product((0, 1), repeat=n) if k is None or sum(b) == k}
    return sorted(seen)


def main() -> None:
    counts = [len(necklaces(n)) for n in range(1, 9)]
    print("necklaces n=1..8:", counts)
    assert counts == [2, 3, 4, 6, 8, 14, 20, 36]
    for r in necklaces(6, 3):
        print("".join("x" if b else "." for b in r))
    assert len(necklaces(8, 3)) == 7
    print("ok")


if __name__ == "__main__":
    main()
