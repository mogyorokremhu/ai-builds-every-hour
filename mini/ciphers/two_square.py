"""Two-square cipher (horizontal): two keyed 5x5 squares side by side (I/J merged).
Usage: python two_square.py [-d] key1 key2 "text" """
import string
import sys

ALPHA = string.ascii_uppercase.replace("J", "")


def grid(key: str) -> str:
    seen: list[str] = []
    for c in (key.upper().replace("J", "I") + ALPHA):
        if c in ALPHA and c not in seen:
            seen.append(c)
    return "".join(seen)


def _prep(text: str) -> str:
    s = "".join(c for c in text.upper().replace("J", "I") if c in ALPHA)
    return s + ("X" if len(s) % 2 else "")


def crypt(text: str, k1: str, k2: str, decrypt: bool = False) -> str:
    left, right = grid(k1), grid(k2)
    s = _prep(text)
    out = []
    for i in range(0, len(s), 2):
        a, b = s[i], s[i + 1]
        if not decrypt:
            r1, c1 = divmod(left.index(a), 5)
            r2, c2 = divmod(right.index(b), 5)
            out.append(right[r1 * 5 + c2] + left[r2 * 5 + c1])
        else:
            r1, c2 = divmod(right.index(a), 5)
            r2, c1 = divmod(left.index(b), 5)
            out.append(left[r1 * 5 + c1] + right[r2 * 5 + c2])
    return "".join(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    dec = bool(args) and args[0] == "-d"
    if dec:
        args = args[1:]
    if len(args) != 3:
        ct = crypt("MEETATDAWNX", "EXAMPLE", "KEYWORD")
        print(ct, crypt(ct, "EXAMPLE", "KEYWORD", True))
    else:
        print(crypt(args[2], args[0], args[1], dec))
