#!/usr/bin/env python3
"""squeeze.py - collapse runs of blank lines and/or spaces.

Usage: python squeeze.py [-s] [FILE]   (-s also collapses repeated spaces)
Run --selftest for checks.
"""
import re
import sys


def squeeze(text: str, spaces: bool = False) -> str:
    lines = text.splitlines()
    out, blank = [], False
    for line in lines:
        line = line.rstrip()
        if spaces:
            line = re.sub(r"(?<=\S) {2,}", " ", line)
        if not line:
            if blank:
                continue
            blank = True
        else:
            blank = False
        out.append(line)
    return "\n".join(out)


def selftest() -> None:
    assert squeeze("a\n\n\n\nb") == "a\n\nb"
    assert squeeze("a   b", spaces=True) == "a b"
    assert squeeze("  a   b", spaces=True) == "  a b"
    assert squeeze("x  \ny") == "x\ny"
    print("squeeze: ok")


def main(argv: list) -> None:
    if "--selftest" in argv:
        return selftest()
    spaces = "-s" in argv
    if spaces:
        argv.remove("-s")
    data = open(argv[0]).read() if argv else sys.stdin.read()
    print(squeeze(data, spaces))


if __name__ == "__main__":
    main(sys.argv[1:])
