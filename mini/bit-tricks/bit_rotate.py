"""Bit rotation and byte swapping for fixed-width integers."""


def rotl(x: int, k: int, w: int = 32) -> int:
    k %= w
    m = (1 << w) - 1
    return ((x << k) | (x >> (w - k))) & m


def rotr(x: int, k: int, w: int = 32) -> int:
    return rotl(x, w - (k % w), w)


def bswap(x: int, w: int = 32) -> int:
    return int.from_bytes(x.to_bytes(w // 8, "big"), "little")


if __name__ == "__main__":
    assert rotl(0x80000001, 1) == 0x00000003
    assert rotr(0x00000003, 1) == 0x80000001
    assert rotl(0x12345678, 8) == 0x34567812
    assert bswap(0x12345678) == 0x78563412
    assert all(rotr(rotl(v, 5, 16), 5, 16) == v for v in range(0, 65536, 997))
    print(f"rotl(0x12345678, 8) = {rotl(0x12345678, 8):#010x}")
    print(f"bswap(0x12345678)   = {bswap(0x12345678):#010x}")
    print("ok")
