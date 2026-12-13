#!/usr/bin/env python3
"""Count identical lines and print them most frequent first (like `sort | uniq -c | sort -rn`).

usage: tally.py [-n TOP] [-i] [file]     -i ignores case      tally.py --selftest
"""
import sys
from collections import Counter

def tally(lines, ignore_case=False):
    c = Counter(l.lower() if ignore_case else l for l in lines if l.strip())
    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))

def selftest():
    r = tally(["b", "a", "b", "", "A"], ignore_case=True)
    assert r == [("a", 2), ("b", 2)], r
    assert tally(["x", "y", "x"]) == [("x", 2), ("y", 1)]
    print("tally ok")

def main(argv):
    if "--selftest" in argv:
        return selftest()
    top = None
    if "-n" in argv:
        i = argv.index("-n"); top = int(argv[i + 1]); del argv[i:i + 2]
    ic = "-i" in argv
    files = [a for a in argv if not a.startswith("-")]
    src = open(files[0]) if files else sys.stdin
    for line, n in tally(src.read().splitlines(), ic)[:top]:
        print(f"{n:>6}  {line}")

if __name__ == "__main__":
    main(sys.argv[1:])
