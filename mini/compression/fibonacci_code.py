"""Fibonacci (Zeckendorf) universal code: every integer >= 1 as non-adjacent Fibonacci terms plus a final 1."""


def fibs_upto(n: int) -> list[int]:
    out = [1, 2]
    while out[-1] <= n:
        out.append(out[-1] + out[-2])
    return out


def encode(n: int) -> str:
    if n < 1:
        raise ValueError("n must be >= 1")
    fibs = [f for f in fibs_upto(n) if f <= n]
    bits = ["0"] * len(fibs)
    for i in range(len(fibs) - 1, -1, -1):
        if fibs[i] <= n:
            bits[i] = "1"
            n -= fibs[i]
    return "".join(bits) + "1"  # terminator makes "11" unique


def decode_stream(bits: str) -> list[int]:
    fibs = fibs_upto(10 ** 12)
    out, cur, prev = [], 0, "0"
    idx = 0
    for b in bits:
        if b == "1" and prev == "1":
            out.append(cur)
            cur, idx, prev = 0, 0, "0"
            continue
        if b == "1":
            cur += fibs[idx]
        idx += 1
        prev = b
    return out


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 11, 100, 1000]
    for n in nums:
        print(n, encode(n))
    stream = "".join(encode(n) for n in nums)
    assert decode_stream(stream) == nums
    print("round trip ok:", decode_stream(stream))
