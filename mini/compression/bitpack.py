"""Fixed-width bit packing: store integers using only as many bits as the largest needs."""


def width_for(values: list[int]) -> int:
    return max(1, max(values, default=0).bit_length())


def pack(values: list[int]) -> tuple[int, int, bytes]:
    """Return (width, count, data). Values must be non-negative."""
    if any(v < 0 for v in values):
        raise ValueError("non-negative values only")
    w, acc = width_for(values), 0
    for v in values:
        acc = (acc << w) | v
    total = w * len(values)
    pad = (-total) % 8
    return w, len(values), (acc << pad).to_bytes((total + pad) // 8, "big")


def unpack(width: int, count: int, data: bytes) -> list[int]:
    total = width * count
    acc = int.from_bytes(data, "big") >> (len(data) * 8 - total)
    mask = (1 << width) - 1
    return [(acc >> (width * (count - 1 - i))) & mask for i in range(count)]


if __name__ == "__main__":
    vals = [3, 7, 0, 5, 2, 6, 1, 4, 7]
    w, n, data = pack(vals)
    assert unpack(w, n, data) == vals
    print(f"{n} values, {w} bits each -> {len(data)} bytes (vs {n} bytes raw)")
