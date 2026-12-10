#!/usr/bin/env python3
"""Pigpen (Freemason) cipher rendered as text: each letter maps to a grid cell plus an optional dot.

Letters A-I use the plain tic-tac-toe grid, J-R the same grid with a dot, S-Z the two X shapes.
Output tokens look like 'G5' (grid cell 5) / 'G5.' (dotted) / 'X1', 'X2'... Usage: pigpen_text.py [-d] TEXT
"""
import sys

GRID = {}
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i, ch in enumerate(LETTERS[:9]):
    GRID[ch] = f"G{i + 1}"
for i, ch in enumerate(LETTERS[9:18]):
    GRID[ch] = f"G{i + 1}."
for i, ch in enumerate(LETTERS[18:22]):
    GRID[ch] = f"X{i + 1}"
for i, ch in enumerate(LETTERS[22:]):
    GRID[ch] = f"X{i + 1}."
REV = {v: k for k, v in GRID.items()}


def encrypt(text: str) -> str:
    return " ".join(GRID[c] if c in GRID else "/" for c in text.upper() if c.isalpha() or c == " ")


def decrypt(code: str) -> str:
    return "".join(" " if t == "/" else REV[t] for t in code.split())


if __name__ == "__main__":
    args = sys.argv[1:]
    dec = bool(args and args[0] == "-d")
    msg = " ".join(args[1:] if dec else args) or "HELLO WORLD"
    print(decrypt(msg) if dec else encrypt(msg))
