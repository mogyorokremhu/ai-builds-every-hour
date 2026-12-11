"""Punycode (RFC 3492) encoder/decoder, checked against Python's built-in codec."""
BASE, TMIN, TMAX, SKEW, DAMP, INITIAL_BIAS, INITIAL_N = 36, 1, 26, 38, 700, 72, 128


def _adapt(delta: int, numpoints: int, first: bool) -> int:
    delta = delta // DAMP if first else delta // 2
    delta += delta // numpoints
    k = 0
    while delta > ((BASE - TMIN) * TMAX) // 2:
        delta //= BASE - TMIN
        k += BASE
    return k + (BASE - TMIN + 1) * delta // (delta + SKEW)


def _digit(d: int) -> str:
    return chr(ord("a") + d) if d < 26 else chr(ord("0") + d - 26)


def encode(text: str) -> str:
    out = [c for c in text if ord(c) < 128]
    b = h = len(out)
    if b:
        out.append("-")
    n, delta, bias = INITIAL_N, 0, INITIAL_BIAS
    while h < len(text):
        m = min(ord(c) for c in text if ord(c) >= n)
        delta += (m - n) * (h + 1)
        n = m
        for c in text:
            if ord(c) < n:
                delta += 1
            elif ord(c) == n:
                q = delta
                k = BASE
                while True:
                    t = TMIN if k <= bias else TMAX if k >= bias + TMAX else k - bias
                    if q < t:
                        break
                    out.append(_digit(t + (q - t) % (BASE - t)))
                    q = (q - t) // (BASE - t)
                    k += BASE
                out.append(_digit(q))
                bias = _adapt(delta, h + 1, h == b)
                delta = 0
                h += 1
        delta += 1
        n += 1
    return "".join(out)


def decode(code: str) -> str:
    basic, _, rest = code.rpartition("-")
    out = list(basic)
    n, i, bias, pos = INITIAL_N, 0, INITIAL_BIAS, 0
    while pos < len(rest):
        oldi, w, k = i, 1, BASE
        while True:
            c = rest[pos]; pos += 1
            d = ord(c) - ord("a") if c.isalpha() else ord(c) - ord("0") + 26
            i += d * w
            t = TMIN if k <= bias else TMAX if k >= bias + TMAX else k - bias
            if d < t:
                break
            w *= BASE - t
            k += BASE
        bias = _adapt(i - oldi, len(out) + 1, oldi == 0)
        n += i // (len(out) + 1)
        i %= len(out) + 1
        out.insert(i, chr(n))
        i += 1
    return "".join(out)


def to_idna_label(label: str) -> str:
    return label if label.isascii() else "xn--" + encode(label)


if __name__ == "__main__":
    for s in ["bücher", "münchen", "日本語", "ドメイン名例", "a-b", "ascii"]:
        e = encode(s)
        assert e == s.encode("punycode").decode(), s
        assert decode(e) == s, s
        print(f"{s} -> {e} -> {to_idna_label(s)}")
    print("ok")
