"""Measure the avalanche effect of several hashes (flip one input bit, count output bit flips)."""
import random
import zlib
from xxhash32 import xxh32


def fnv1a(b: bytes) -> int:
    h = 2166136261
    for c in b:
        h = ((h ^ c) * 16777619) & 0xFFFFFFFF
    return h


HASHES = {"crc32": zlib.crc32, "fnv1a": fnv1a, "xxh32": xxh32}


def avalanche(fn, trials: int = 300, size: int = 16, seed: int = 1) -> float:
    """Average fraction of output bits flipped per single input-bit flip (ideal 0.5)."""
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        data = bytearray(rng.randrange(256) for _ in range(size))
        base = fn(bytes(data))
        bit = rng.randrange(size * 8)
        data[bit // 8] ^= 1 << (bit % 8)
        total += bin(base ^ fn(bytes(data))).count("1")
    return total / (trials * 32)


if __name__ == "__main__":
    for name, fn in HASHES.items():
        print(f"{name:6s} {avalanche(fn):.3f}")
