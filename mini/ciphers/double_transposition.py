"""Double columnar transposition: apply a keyed columnar transposition twice.
Usage: python double_transposition.py [-d] key1 key2 "text" """
import sys


def _order(key: str) -> list[int]:
    return sorted(range(len(key)), key=lambda i: (key[i], i))


def _enc(text: str, key: str) -> str:
    cols = [text[i::len(key)] for i in range(len(key))]
    return "".join(cols[i] for i in _order(key))


def _dec(text: str, key: str) -> str:
    n, k = len(text), len(key)
    lens = [n // k + (1 if i < n % k else 0) for i in range(k)]
    cols: dict[int, str] = {}
    pos = 0
    for i in _order(key):
        cols[i] = text[pos:pos + lens[i]]
        pos += lens[i]
    return "".join(cols[c][r] for r in range(n // k + 1) for c in range(k) if r < len(cols[c]))


def encrypt(text: str, k1: str, k2: str) -> str:
    return _enc(_enc(text, k1), k2)


def decrypt(text: str, k1: str, k2: str) -> str:
    return _dec(_dec(text, k2), k1)


if __name__ == "__main__":
    a = sys.argv[1:]
    dec = a and a[0] == "-d"
    if dec:
        a = a[1:]
    k1, k2, t = (a + ["ZEBRAS", "STRIPE", "ATTACKATDAWN"])[:3] if len(a) < 3 else a[:3]
    print((decrypt if dec else encrypt)(t.replace(" ", "").upper(), k1.upper(), k2.upper()))
