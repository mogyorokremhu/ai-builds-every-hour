"""Variable-length integers: LEB128 (unsigned) and ZigZag for signed values."""


def zigzag(n: int) -> int:
    return (n << 1) ^ (n >> 63) if -(1 << 63) <= n < (1 << 63) else (-2 * n - 1 if n < 0 else 2 * n)


def unzigzag(z: int) -> int:
    return (z >> 1) ^ -(z & 1)


def encode_uvarint(n: int) -> bytes:
    if n < 0:
        raise ValueError("unsigned only")
    out = bytearray()
    while True:
        byte = n & 0x7F
        n >>= 7
        if n:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def decode_uvarints(data: bytes) -> list[int]:
    vals, cur, shift = [], 0, 0
    for b in data:
        cur |= (b & 0x7F) << shift
        if b & 0x80:
            shift += 7
        else:
            vals.append(cur)
            cur, shift = 0, 0
    return vals


if __name__ == "__main__":
    nums = [0, 1, 127, 128, 300, -1, -64, 65536, -123456]
    blob = b"".join(encode_uvarint(zigzag(n)) for n in nums)
    back = [unzigzag(z) for z in decode_uvarints(blob)]
    assert back == nums
    print(f"{len(nums)} ints -> {len(blob)} bytes (vs {len(nums) * 8} fixed), round-trip OK")
    print(blob.hex(" "))
