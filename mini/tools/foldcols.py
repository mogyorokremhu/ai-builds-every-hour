#!/usr/bin/env python3
"""Lay a list of lines out in N columns, filling down first (like `column`/`pr -N`).

usage: foldcols.py [-n COLS] [-w WIDTH] [file]     foldcols.py --selftest
"""
import sys

def fold(items, cols):
    rows = -(-len(items) // cols) if items else 0
    width = max((len(s) for s in items), default=0)
    out = []
    for r in range(rows):
        cells = [items[c * rows + r] for c in range(cols) if c * rows + r < len(items)]
        out.append("  ".join(s.ljust(width) for s in cells).rstrip())
    return out

def selftest():
    assert fold(["a", "b", "c", "d", "e"], 2) == ["a  d", "b  e", "c"]
    assert fold([], 3) == []
    assert fold(["x", "yy"], 1) == ["x", "yy"]
    print("foldcols ok")

def main(argv):
    if "--selftest" in argv:
        return selftest()
    cols = 3
    if "-n" in argv:
        i = argv.index("-n"); cols = int(argv[i + 1]); del argv[i:i + 2]
    files = [a for a in argv if not a.startswith("-")]
    src = open(files[0]) if files else sys.stdin
    print("\n".join(fold([l for l in src.read().splitlines() if l], cols)))

if __name__ == "__main__":
    main(sys.argv[1:])
