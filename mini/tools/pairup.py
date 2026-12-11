#!/usr/bin/env python3
"""Join two files line by line (like `paste`), with `-d` delimiter; shorter file is padded.

usage: pairup.py a.txt b.txt [-d ,]        pairup.py --selftest
"""
import sys
from itertools import zip_longest

def pair(a, b, delim="\t"):
    return [f"{x or ''}{delim}{y or ''}" for x, y in zip_longest(a, b)]

def selftest():
    assert pair(["a", "b"], ["1"], ",") == ["a,1", "b,"]
    assert pair([], ["z"]) == ["\tz"]
    print("ok")

def main(argv):
    if "--selftest" in argv:
        return selftest()
    delim = "\t"
    if "-d" in argv:
        i = argv.index("-d")
        delim = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    a, b = (open(p).read().splitlines() for p in argv[:2])
    print("\n".join(pair(a, b, delim)))

if __name__ == "__main__":
    main(sys.argv[1:])
