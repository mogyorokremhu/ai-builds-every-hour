"""Prime gaps: find record-setting gaps between consecutive primes with a sieve."""


def sieve(n: int) -> list[int]:
    flags = bytearray([1]) * (n + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return [i for i, f in enumerate(flags) if f]


def record_gaps(limit: int) -> list[tuple[int, int]]:
    """Return (gap, starting prime) each time a new maximal gap appears."""
    ps = sieve(limit)
    best, out = 0, []
    for a, b in zip(ps, ps[1:]):
        if b - a > best:
            best = b - a
            out.append((best, a))
    return out


if __name__ == "__main__":
    for gap, p in record_gaps(10000):
        print(f"gap {gap:3d} after {p}")
    assert record_gaps(100)[-1] == (8, 89)
