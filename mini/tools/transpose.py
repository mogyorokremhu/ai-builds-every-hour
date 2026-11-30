#!/usr/bin/env python3
"""transpose.py - swap rows and columns of delimited text.

Usage: python transpose.py [-d DELIM] [FILE]   (reads stdin without FILE)
Short rows are padded with empty fields. Run --selftest for checks.
"""
import sys
from itertools import zip_longest


def transpose(text: str, delim: str = ",") -> str:
    rows = [line.split(delim) for line in text.splitlines()]
    cols = zip_longest(*rows, fillvalue="")
    return "\n".join(delim.join(c) for c in cols)


def selftest() -> None:
    assert transpose("a,b,c\n1,2,3") == "a,1\nb,2\nc,3"
    assert transpose("a,b\n1") == "a,1\nb,"
    assert transpose("") == ""
    assert transpose("x\ty\n1\t2", "\t") == "x\t1\ny\t2"
    print("transpose: ok")


def main(argv: list) -> None:
    if "--selftest" in argv:
        return selftest()
    delim = ","
    if "-d" in argv:
        i = argv.index("-d")
        delim = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    data = open(argv[0]).read() if argv else sys.stdin.read()
    print(transpose(data, delim))


if __name__ == "__main__":
    main(sys.argv[1:])
