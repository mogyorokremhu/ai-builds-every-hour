"""Straddling checkerboard: letters -> digits of variable length (1 or 2), then optional digit shift.
Usage: python straddling_checkerboard.py [-d] "text" """
import string
import sys

TOP = "ETAONRIS"         # most frequent letters get single digits
BLANKS = (2, 6)          # columns left empty in the top row; they become row prefixes


def board(top: str = TOP, blanks: tuple[int, int] = BLANKS) -> dict[str, str]:
    cols = [c for c in range(10) if c not in blanks]
    table = {top[i]: str(cols[i]) for i in range(len(top))}
    rest = [c for c in string.ascii_uppercase if c not in top] + [".", "/"]
    for n, ch in enumerate(rest):
        table[ch] = f"{blanks[n // 10]}{n % 10}"
    return table


def encrypt(text: str) -> str:
    t = board()
    return "".join(t[c] for c in text.upper() if c in t)


def decrypt(digits: str) -> str:
    inv = {v: k for k, v in board().items()}
    out, i = [], 0
    while i < len(digits):
        code = digits[i] if digits[i] in inv else digits[i:i + 2]
        out.append(inv[code])
        i += len(code)
    return "".join(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    dec = bool(args) and args[0] == "-d"
    if dec:
        args = args[1:]
    msg = " ".join(args) or ("0123456789" if dec else "ATTACK AT DAWN")
    print(decrypt(msg) if dec else encrypt(msg))
