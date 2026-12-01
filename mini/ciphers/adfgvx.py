"""ADFGVX cipher: 6x6 Polybius square (A-Z0-9) fractionation + columnar transposition.
Usage: python adfgvx.py [-d] square_key column_key "text" """
import string
import sys

LABELS = "ADFGVX"
ALPHABET = string.ascii_uppercase + string.digits


def square(key: str) -> str:
    seen: list[str] = []
    for c in key.upper() + ALPHABET:
        if c in ALPHABET and c not in seen:
            seen.append(c)
    return "".join(seen)


def _order(key: str) -> list[int]:
    return sorted(range(len(key)), key=lambda i: (key[i], i))


def encrypt(text: str, sq_key: str, col_key: str) -> str:
    sq = square(sq_key)
    frac = "".join(LABELS[sq.index(c) // 6] + LABELS[sq.index(c) % 6]
                   for c in text.upper() if c in ALPHABET)
    k = col_key.upper()
    cols = [frac[i::len(k)] for i in range(len(k))]
    return "".join(cols[i] for i in _order(k))


def decrypt(text: str, sq_key: str, col_key: str) -> str:
    sq = square(sq_key)
    k = col_key.upper()
    n, w = len(text), len(k)
    full, extra = divmod(n, w)
    lengths = [full + (1 if i < extra else 0) for i in range(w)]
    cols: list[str] = [""] * w
    pos = 0
    for i in _order(k):
        cols[i] = text[pos:pos + lengths[i]]
        pos += lengths[i]
    frac = "".join(cols[i][r] for r in range(full + 1) for i in range(w) if r < len(cols[i]))
    return "".join(sq[LABELS.index(frac[i]) * 6 + LABELS.index(frac[i + 1])]
                   for i in range(0, len(frac) - 1, 2))


if __name__ == "__main__":
    args = sys.argv[1:]
    dec = bool(args) and args[0] == "-d"
    if dec:
        args = args[1:]
    if len(args) != 3:
        pt = "ATTACK AT 1200"
        ct = encrypt(pt, "PRIVACY", "GERMAN")
        print(ct)
        print(decrypt(ct, "PRIVACY", "GERMAN"))
    else:
        print((decrypt if dec else encrypt)(args[2], args[0], args[1]))
