#!/usr/bin/env python3
"""Base16/32/64/85 codecs as a tiny multi-codec 'cipher' (encoding, not secrecy).

Usage: base_xx.py [-d] CODEC TEXT   where CODEC is one of b16 b32 b64 a85 b85
"""
import base64
import sys

CODECS = {
    "b16": (base64.b16encode, base64.b16decode),
    "b32": (base64.b32encode, base64.b32decode),
    "b64": (base64.b64encode, base64.b64decode),
    "a85": (base64.a85encode, base64.a85decode),
    "b85": (base64.b85encode, base64.b85decode),
}


def encode(codec: str, text: str) -> str:
    return CODECS[codec][0](text.encode()).decode()


def decode(codec: str, text: str) -> str:
    return CODECS[codec][1](text.encode()).decode()


if __name__ == "__main__":
    a = sys.argv[1:]
    dec = bool(a and a[0] == "-d")
    if dec:
        a = a[1:]
    codec = a[0] if a and a[0] in CODECS else "b64"
    rest = a[1:] if a and a[0] in CODECS else a
    msg = " ".join(rest) or "hello"
    print(decode(codec, msg) if dec else encode(codec, msg))
