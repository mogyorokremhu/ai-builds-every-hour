"""Parity steganography: each byte of a carrier stores one bit as its parity (sum of nibble bits)."""
import random


def parity(b: int) -> int:
    return bin(b).count("1") & 1


def embed(carrier: bytearray, secret: bytes) -> bytearray:
    bits = [(x >> (7 - i)) & 1 for x in secret for i in range(8)]
    if len(bits) > len(carrier):
        raise ValueError("carrier too small")
    out = bytearray(carrier)
    for i, bit in enumerate(bits):
        if parity(out[i]) != bit:
            out[i] ^= 1  # flipping the lowest bit toggles parity
    return out


def extract(carrier: bytes, n: int) -> bytes:
    bits = [parity(b) for b in carrier[: n * 8]]
    return bytes(int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, n * 8, 8))


if __name__ == "__main__":
    rng = random.Random(7)
    data = bytearray(rng.randrange(256) for _ in range(200))
    st = embed(data, b"parity!")
    assert extract(st, 7) == b"parity!"
    print("changed bytes:", sum(a != b for a, b in zip(data, st)), "of", len(data))
    print("ok")
