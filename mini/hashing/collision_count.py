"""Empirical birthday-collision counts for truncated hashes vs. the theoretical expectation."""
import hashlib


def collisions(n: int, bits: int) -> int:
    seen, c = set(), 0
    mask = (1 << bits) - 1
    for i in range(n):
        h = int.from_bytes(hashlib.sha256(str(i).encode()).digest()[:8], "big") & mask
        if h in seen:
            c += 1
        seen.add(h)
    return c


def expected(n: int, bits: int) -> float:
    return n * (n - 1) / 2 / (1 << bits)


if __name__ == "__main__":
    for bits in (16, 20, 24):
        n = 5000
        print(f"{bits} bits, n={n}: observed {collisions(n, bits)}, expected ~{expected(n, bits):.1f}")
