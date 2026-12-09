"""4-to-2 priority encoder from gates: the highest asserted input wins; `valid` flags any input."""


def encode(i0: int, i1: int, i2: int, i3: int) -> tuple[int, int, int]:
    """Return (y1, y0, valid)."""
    y1 = i3 | i2
    y0 = i3 | ((1 - i2) & i1)
    valid = i0 | i1 | i2 | i3
    return y1, y0, valid


if __name__ == "__main__":
    for n in range(16):
        bits = [(n >> k) & 1 for k in range(4)]
        y1, y0, v = encode(*bits)
        highest = max((k for k in range(4) if bits[k]), default=None)
        if highest is None:
            assert v == 0
        else:
            assert v == 1 and y1 * 2 + y0 == highest, bits
    print("ok")
