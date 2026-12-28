"""Bencode (BitTorrent) encoder/decoder: ints, byte strings, lists, dicts."""


def decode(data: bytes):
    val, end = _dec(data, 0)
    if end != len(data):
        raise ValueError("trailing data")
    return val


def _dec(d: bytes, i: int):
    c = d[i:i + 1]
    if c == b"i":
        e = d.index(b"e", i)
        return int(d[i + 1:e]), e + 1
    if c == b"l":
        i += 1
        out = []
        while d[i:i + 1] != b"e":
            v, i = _dec(d, i)
            out.append(v)
        return out, i + 1
    if c == b"d":
        i += 1
        out = {}
        while d[i:i + 1] != b"e":
            k, i = _dec(d, i)
            v, i = _dec(d, i)
            out[k] = v
        return out, i + 1
    if c.isdigit():
        colon = d.index(b":", i)
        n = int(d[i:colon])
        return d[colon + 1:colon + 1 + n], colon + 1 + n
    raise ValueError(f"bad byte at {i}")


def encode(v) -> bytes:
    if isinstance(v, int):
        return b"i%de" % v
    if isinstance(v, (bytes, str)):
        b = v.encode() if isinstance(v, str) else v
        return b"%d:%s" % (len(b), b)
    if isinstance(v, list):
        return b"l" + b"".join(encode(x) for x in v) + b"e"
    if isinstance(v, dict):
        items = sorted((k.encode() if isinstance(k, str) else k, x) for k, x in v.items())
        return b"d" + b"".join(encode(k) + encode(x) for k, x in items) + b"e"
    raise TypeError(type(v))


if __name__ == "__main__":
    s = b"d3:bar4:spam3:fooi42e4:listl1:a1:bee"
    v = decode(s)
    print(v)
    assert encode(v) == s
