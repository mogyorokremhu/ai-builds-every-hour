"""xxHash32 implementation checked against published vectors."""
P1, P2, P3, P4, P5 = 2654435761, 2246822519, 3266489917, 668265263, 374761393
M = 0xFFFFFFFF


def rotl(x: int, r: int) -> int:
    return ((x << r) | (x >> (32 - r))) & M


def _round(acc: int, inp: int) -> int:
    return (rotl((acc + inp * P2) & M, 13) * P1) & M


def xxh32(data: bytes, seed: int = 0) -> int:
    n, i = len(data), 0
    if n >= 16:
        v = [(seed + P1 + P2) & M, (seed + P2) & M, seed & M, (seed - P1) & M]
        while i <= n - 16:
            for k in range(4):
                v[k] = _round(v[k], int.from_bytes(data[i:i + 4], "little"))
                i += 4
        h = (rotl(v[0], 1) + rotl(v[1], 7) + rotl(v[2], 12) + rotl(v[3], 18)) & M
    else:
        h = (seed + P5) & M
    h = (h + n) & M
    while i <= n - 4:
        h = (rotl((h + int.from_bytes(data[i:i + 4], "little") * P3) & M, 17) * P4) & M
        i += 4
    while i < n:
        h = (rotl((h + data[i] * P5) & M, 11) * P1) & M
        i += 1
    h ^= h >> 15
    h = (h * P2) & M
    h ^= h >> 13
    h = (h * P3) & M
    h ^= h >> 16
    return h


if __name__ == "__main__":
    assert xxh32(b"") == 0x02CC5D05
    assert xxh32(b"", 1) == 0x0B2CB792
    print(hex(xxh32(b"Hello, world!")), hex(xxh32(b"a" * 100)))
