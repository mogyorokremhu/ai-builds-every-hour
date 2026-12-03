"""Bob Jenkins' one-at-a-time hash (32-bit) with avalanche check."""


def one_at_a_time(data: bytes) -> int:
    h = 0
    for b in data:
        h = (h + b) & 0xFFFFFFFF
        h = (h + (h << 10)) & 0xFFFFFFFF
        h ^= h >> 6
    h = (h + (h << 3)) & 0xFFFFFFFF
    h ^= h >> 11
    h = (h + (h << 15)) & 0xFFFFFFFF
    return h


def avalanche(msg: bytes = b"hello world") -> float:
    """Average fraction of output bits flipped when one input bit flips."""
    base = one_at_a_time(msg)
    total = 0
    n = len(msg) * 8
    for i in range(n):
        m = bytearray(msg)
        m[i // 8] ^= 1 << (i % 8)
        total += bin(base ^ one_at_a_time(bytes(m))).count("1")
    return total / (n * 32)


if __name__ == "__main__":
    # published vectors
    assert one_at_a_time(b"a") == 0xCA2E9442
    assert one_at_a_time(b"The quick brown fox jumps over the lazy dog") == 0x519E91F5
    print(hex(one_at_a_time(b"a")))
    print("avalanche: %.3f (ideal 0.5)" % avalanche())
    print("ok")
