"""Vernam / one-time pad over A-Z: random pad generation, encrypt and decrypt.
Usage: python vernam.py "TEXT" [PAD]   (no PAD -> generates one)   |   -d "CIPHER" PAD"""
import random
import sys


def letters(s: str) -> str:
    return "".join(c for c in s.upper() if "A" <= c <= "Z")


def make_pad(n: int, rng=random) -> str:
    return "".join(rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(n))


def vernam(text: str, pad: str, decrypt: bool = False) -> str:
    t, p = letters(text), letters(pad)
    if len(p) < len(t):
        raise ValueError("pad shorter than message")
    sign = -1 if decrypt else 1
    return "".join(chr((ord(a) - 65 + sign * (ord(b) - 65)) % 26 + 65) for a, b in zip(t, p))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "-d":
        print(vernam(a[1], a[2], True))
    else:
        msg = a[0] if a else "ATTACKATDAWN"
        pad = a[1] if len(a) > 1 else make_pad(len(letters(msg)))
        print("pad:   ", pad)
        print("cipher:", vernam(msg, pad))
