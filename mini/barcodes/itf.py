"""Interleaved 2 of 5 (ITF): encodes digit pairs, first digit in the bars, second in the spaces."""
import sys

PATTERNS = {"0": "nnwwn", "1": "wnnnw", "2": "nwnnw", "3": "wwnnn", "4": "nnwnw",
            "5": "wnwnn", "6": "nwwnn", "7": "nnnww", "8": "wnnwn", "9": "nwnwn"}


def elements(digits: str) -> str:
    """n/w element string including start (nnnn) and stop (wnn); odd lengths get a leading 0."""
    if not digits.isdigit():
        raise ValueError("ITF encodes digits only")
    if len(digits) % 2:
        digits = "0" + digits
    out = "nnnn"
    for a, b in zip(digits[0::2], digits[1::2]):
        out += "".join(x + y for x, y in zip(PATTERNS[a], PATTERNS[b]))
    return out + "wnn"


def render(digits: str, wide: int = 3) -> str:
    """Bars ('#') and spaces (' '); even-indexed elements are bars."""
    return "".join(("#" if i % 2 == 0 else " ") * (wide if e == "w" else 1)
                   for i, e in enumerate(elements(digits)))


def decode(elems: str) -> str:
    """Inverse of :func:`elements`."""
    if not (elems.startswith("nnnn") and elems.endswith("wnn")):
        raise ValueError("missing start/stop")
    body = elems[4:-3]
    rev = {v: k for k, v in PATTERNS.items()}
    out = ""
    for i in range(0, len(body), 10):
        chunk = body[i:i + 10]
        out += rev[chunk[0::2]] + rev[chunk[1::2]]
    return out


if __name__ == "__main__":
    code = sys.argv[1] if len(sys.argv) > 1 else "123456"
    e = elements(code)
    print(render(code))
    assert decode(e) == code.zfill(len(code) + len(code) % 2)
    print("decoded OK:", decode(e))
