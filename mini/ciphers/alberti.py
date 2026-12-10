#!/usr/bin/env python3
"""Alberti cipher disk (simplified): a fixed inner mixed alphabet slid against the outer ring.

Usage: alberti.py [-d] KEYLETTER TEXT   (KEYLETTER = the inner-disk letter aligned with A at start)
"""
import sys

OUTER = "ABCDEFGHIKLMNOPQRSTVXYZ"  # classic 23-letter outer ring
INNER = "GKLNPRTUZXYSOMQIHFDBACE"


def _norm(t: str) -> str:
    return t.upper().replace("J", "I").replace("U", "V").replace("W", "V")


def encrypt(key: str, text: str, nulls: str = "") -> str:
    shift = INNER.index(key.upper()) if key.upper() in INNER else 0
    out = []
    for c in _norm(text):
        if c in OUTER:
            out.append(INNER[(OUTER.index(c) + shift) % len(INNER)])
    return "".join(out)


def decrypt(key: str, text: str) -> str:
    shift = INNER.index(key.upper()) if key.upper() in INNER else 0
    return "".join(OUTER[(INNER.index(c) - shift) % len(OUTER)] for c in text.upper() if c in INNER)


if __name__ == "__main__":
    a = sys.argv[1:]
    dec = bool(a and a[0] == "-d")
    if dec:
        a = a[1:]
    k = a[0] if a else "G"
    m = " ".join(a[1:]) or "ATTACK AT DAWN"
    print(decrypt(k, m) if dec else encrypt(k, m))
