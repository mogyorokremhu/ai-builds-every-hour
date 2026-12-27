"""Adaptive Rice coding: the parameter k follows a running mean of recent values."""


def rice(n: int, k: int) -> str:
    q, r = n >> k, n & ((1 << k) - 1)
    return "1" * q + "0" + (format(r, f"0{k}b") if k else "")


def encode(values: list[int]) -> str:
    out, mean = [], 8.0
    for v in values:
        k = max(0, int(mean).bit_length() - 1)
        out.append(rice(v, k))
        mean = 0.75 * mean + 0.25 * v
    return "".join(out)


def decode(bits: str, count: int) -> list[int]:
    res, pos, mean = [], 0, 8.0
    for _ in range(count):
        k = max(0, int(mean).bit_length() - 1)
        q = 0
        while bits[pos] == "1":
            q += 1
            pos += 1
        pos += 1
        r = int(bits[pos:pos + k], 2) if k else 0
        pos += k
        v = (q << k) | r
        res.append(v)
        mean = 0.75 * mean + 0.25 * v
    return res


if __name__ == "__main__":
    data = [3, 5, 4, 90, 110, 95, 2, 1, 0, 3, 200, 7]
    bits = encode(data)
    assert decode(bits, len(data)) == data
    print(f"{len(data)} values -> {len(bits)} bits (fixed 8-bit: {8 * len(data)})")
