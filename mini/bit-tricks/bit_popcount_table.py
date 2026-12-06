"""Popcount lookup tables built by the recurrence pc[i] = pc[i >> 1] + (i & 1)."""


def build(n: int) -> list[int]:
    pc = [0] * (1 << n)
    for i in range(1, 1 << n):
        pc[i] = pc[i >> 1] + (i & 1)
    return pc


def popcount32(x: int, table: list[int]) -> int:
    """Popcount of a 32-bit value using a 16-bit table."""
    return table[x & 0xFFFF] + table[(x >> 16) & 0xFFFF]


if __name__ == "__main__":
    t = build(16)
    for x in (0, 1, 0xFFFFFFFF, 0xDEADBEEF, 0x80000001):
        assert popcount32(x, t) == bin(x).count("1")
    print("table size", len(t), "popcount32(0xDEADBEEF) =", popcount32(0xDEADBEEF, t))
