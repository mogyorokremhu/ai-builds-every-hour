"""Run-length encoding: text form ('3a2b') and byte-pair form, with round-trip checks."""
import re
from itertools import groupby


def rle_text(s: str) -> str:
    return "".join(f"{len(list(g))}{c}" for c, g in groupby(s))


def unrle_text(s: str) -> str:
    return "".join(c * int(n) for n, c in re.findall(r"(\d+)(\D)", s))


def rle_bytes(data: bytes) -> bytes:
    out = bytearray()
    for b, g in groupby(data):
        n = len(list(g))
        while n:
            k = min(n, 255)
            out += bytes((k, b))
            n -= k
    return bytes(out)


def unrle_bytes(data: bytes) -> bytes:
    return b"".join(bytes((data[i + 1],)) * data[i] for i in range(0, len(data), 2))


if __name__ == "__main__":
    assert rle_text("aaabccdddd") == "3a1b2c4d"
    assert unrle_text("3a1b2c4d") == "aaabccdddd"
    blob = b"\x00" * 600 + b"xyz" + b"\xff" * 3
    assert unrle_bytes(rle_bytes(blob)) == blob
    print("rle ok:", rle_text("WWWWBBBWW"), len(rle_bytes(blob)), "bytes for", len(blob))
