#!/usr/bin/env python3
"""Reverse the order of lines (like tac), or with -c reverse the characters in each line.

usage: revlines.py [-c] [file]      revlines.py --selftest
"""
import sys

def rev_lines(lines):
    return list(reversed(lines))

def rev_chars(lines):
    return [l[::-1] for l in lines]

def selftest():
    assert rev_lines(["a", "b", "c"]) == ["c", "b", "a"]
    assert rev_chars(["abc", "", "xy"]) == ["cba", "", "yx"]
    print("revlines ok")

def main(argv):
    if "--selftest" in argv:
        return selftest()
    chars = "-c" in argv
    files = [a for a in argv if not a.startswith("-")]
    src = open(files[0]) if files else sys.stdin
    lines = src.read().splitlines()
    print("\n".join((rev_chars if chars else rev_lines)(lines)))

if __name__ == "__main__":
    main(sys.argv[1:])
