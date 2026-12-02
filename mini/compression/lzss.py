"""LZSS: LZ77 variant that emits literals unless a match is long enough to pay off."""

MIN_MATCH = 3


def encode(data: str, window: int = 255, max_len: int = 18) -> list:
    """Return tokens: ('L', char) literals or ('M', offset, length) matches."""
    out, i = [], 0
    while i < len(data):
        best_len, best_off = 0, 0
        for j in range(max(0, i - window), i):
            k = 0
            while k < max_len and i + k < len(data) and data[j + k] == data[i + k]:
                k += 1
            if k > best_len:
                best_len, best_off = k, i - j
        if best_len >= MIN_MATCH:
            out.append(("M", best_off, best_len))
            i += best_len
        else:
            out.append(("L", data[i]))
            i += 1
    return out


def decode(tokens: list) -> str:
    buf: list[str] = []
    for t in tokens:
        if t[0] == "L":
            buf.append(t[1])
        else:
            _, off, length = t
            for _ in range(length):
                buf.append(buf[-off])
    return "".join(buf)


if __name__ == "__main__":
    text = "abracadabra abracadabra abracadabra!"
    toks = encode(text)
    print(toks)
    assert decode(toks) == text
    print(f"{len(text)} chars -> {len(toks)} tokens, round-trip OK")
