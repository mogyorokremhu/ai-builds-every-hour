"""Crockford Base32 with optional check symbol and ambiguity-tolerant decoding."""
ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
CHECK = ALPHABET + "*~$=U"


def encode(n: int, check: bool = False) -> str:
    out = ""
    m = n
    while m:
        m, r = divmod(m, 32)
        out = ALPHABET[r] + out
    out = out or "0"
    return out + CHECK[n % 37] if check else out


def _normalize(s: str) -> str:
    return s.upper().replace("-", "").replace("O", "0").replace("I", "1").replace("L", "1")


def decode(s: str, check: bool = False) -> int:
    s = _normalize(s)
    sym = None
    if check:
        s, sym = s[:-1], s[-1]
    n = 0
    for c in s:
        n = n * 32 + ALPHABET.index(c)
    if check and CHECK[n % 37] != sym:
        raise ValueError("check symbol mismatch")
    return n


if __name__ == "__main__":
    assert encode(0) == "0" and encode(32) == "10"
    for n in (1, 31, 1234, 10**12):
        assert decode(encode(n)) == n
        assert decode(encode(n, True), True) == n
    assert decode("1o-l") == decode("1011"[:3]) == decode("101")
    try:
        decode("10Z", True)
        raise AssertionError("expected failure")
    except ValueError:
        pass
    print("crockford ok:", encode(1234, True))
