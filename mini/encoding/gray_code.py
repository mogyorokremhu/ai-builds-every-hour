"""Gray code: binary-reflected conversion, sequence generation and bit-flip check."""


def to_gray(n: int) -> int:
    return n ^ (n >> 1)


def from_gray(g: int) -> int:
    n = 0
    while g:
        n ^= g
        g >>= 1
    return n


def sequence(bits: int) -> list[int]:
    return [to_gray(i) for i in range(1 << bits)]


if __name__ == "__main__":
    seq = sequence(4)
    for a, b in zip(seq, seq[1:] + seq[:1]):
        assert bin(a ^ b).count("1") == 1
    assert all(from_gray(to_gray(i)) == i for i in range(4096))
    print(" ".join(f"{g:04b}" for g in seq))
    print("ok")
