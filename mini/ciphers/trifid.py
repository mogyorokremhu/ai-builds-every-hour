"""Trifid cipher: letters -> 3D coordinates in a 3x3x3 cube, fractionated and regrouped.
Usage: python trifid.py [-d] "text" [KEYWORD] [PERIOD]"""
import sys

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ+"


def cube(key: str = "") -> str:
    seen = []
    for c in (key.upper() + ALPHA):
        if c in ALPHA and c not in seen:
            seen.append(c)
    return "".join(seen)


def trifid(text: str, key: str = "", period: int = 5, decrypt: bool = False) -> str:
    sq = cube(key)
    letters = [c for c in text.upper() if c in ALPHA]
    coords = {c: (i // 9, (i // 3) % 3, i % 3) for i, c in enumerate(sq)}
    out = []
    for p in range(0, len(letters), period):
        block = letters[p:p + period]
        n = len(block)
        if not decrypt:
            rows = [[coords[c][d] for c in block] for d in range(3)]
            flat = rows[0] + rows[1] + rows[2]
            out += [sq[flat[i] * 9 + flat[i + 1] * 3 + flat[i + 2]] for i in range(0, 3 * n, 3)]
        else:
            flat = []
            for c in block:
                flat += list(coords[c])
            rows = [flat[:n], flat[n:2 * n], flat[2 * n:]]
            out += [sq[rows[0][i] * 9 + rows[1][i] * 3 + rows[2][i]] for i in range(n)]
    return "".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    d = "-d" in a
    a = [x for x in a if x != "-d"]
    msg = a[0] if a else "HELLO WORLD"
    key = a[1] if len(a) > 1 else ""
    per = int(a[2]) if len(a) > 2 else 5
    print(trifid(msg, key, per, d))
