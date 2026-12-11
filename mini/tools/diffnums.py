#!/usr/bin/env python3
"""Differences between consecutive numbers on stdin (`-p` shows percent change).

usage: printf '1\n4\n9\n' | diffnums.py       diffnums.py --selftest
"""
import sys

def diffs(xs, pct=False):
    out = []
    for a, b in zip(xs, xs[1:]):
        if pct:
            out.append(None if a == 0 else (b - a) / a * 100)
        else:
            out.append(b - a)
    return out

def selftest():
    assert diffs([1, 4, 9]) == [3, 5]
    assert diffs([100, 150, 0], pct=True) == [50.0, -100.0]
    assert diffs([0, 5], pct=True) == [None] and diffs([7]) == []
    print("ok")

def main(argv):
    if "--selftest" in argv:
        return selftest()
    xs = [float(l.split()[0].replace(",", "")) for l in sys.stdin if l.strip()]
    for d in diffs(xs, "-p" in argv):
        if d is None:
            print("n/a")
        elif "-p" in argv:
            print(f"{d:+.2f}%")
        else:
            print(f"{d:+g}")

if __name__ == "__main__":
    main(sys.argv[1:])
