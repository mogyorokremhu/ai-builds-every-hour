"""Count set bits across ranges in O(log n) instead of looping."""


def ones_below(n: int) -> int:
    """Total set bits in all integers 0..n-1."""
    total, p = 0, 1
    while p < n:
        full, rem = divmod(n, p * 2)
        total += full * p + max(0, rem - p)
        p *= 2
    return total


def ones_in_range(lo: int, hi: int) -> int:
    """Total set bits in lo..hi inclusive."""
    return ones_below(hi + 1) - ones_below(lo)


if __name__ == "__main__":
    for n in (0, 1, 2, 7, 8, 100, 1023):
        assert ones_below(n) == sum(bin(i).count("1") for i in range(n)), n
    assert ones_in_range(5, 20) == sum(bin(i).count("1") for i in range(5, 21))
    print("bits in 0..1_000_000:", ones_in_range(0, 1_000_000))
    print("ok")
