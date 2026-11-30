#!/usr/bin/env python3
"""center.py - center (or right-align) lines within a given width.

Usage: python center.py [-w WIDTH] [-r] [FILE]   (default width 80)
Run --selftest for checks.
"""
import sys


def align(text: str, width: int = 80, right: bool = False) -> str:
    out = []
    for line in text.splitlines():
        line = line.strip()
        out.append(line.rjust(width) if right else line.center(width).rstrip())
    return "\n".join(out)


def selftest() -> None:
    assert align("hi", 6) == "  hi"
    assert align("hi", 6, right=True) == "    hi"
    assert align("  a  \nbcd", 5) == "  a\n bcd"
    print("center: ok")


def main(argv: list) -> None:
    if "--selftest" in argv:
        return selftest()
    width, right = 80, False
    if "-w" in argv:
        i = argv.index("-w")
        width = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if "-r" in argv:
        right = True
        argv.remove("-r")
    data = open(argv[0]).read() if argv else sys.stdin.read()
    print(align(data, width, right))


if __name__ == "__main__":
    main(sys.argv[1:])
