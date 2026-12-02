#!/usr/bin/env python3
"""bracketchk - check balanced (), [], {} in a file/stdin and report the first problem. `--selftest` runs checks."""
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}

def check(text):
    """Return None if balanced, else (line, col, message) of the first problem."""
    stack = []
    line, col = 1, 0
    for ch in text:
        col += 1
        if ch == "\n":
            line, col = line + 1, 0
        elif ch in "([{":
            stack.append((ch, line, col))
        elif ch in PAIRS:
            if not stack:
                return (line, col, f"unexpected {ch!r}")
            top, tl, tc = stack.pop()
            if top != PAIRS[ch]:
                return (line, col, f"{ch!r} closes {top!r} opened at {tl}:{tc}")
    if stack:
        ch, tl, tc = stack[-1]
        return (tl, tc, f"unclosed {ch!r}")
    return None

def main(argv):
    text = open(argv[0]).read() if argv else sys.stdin.read()
    res = check(text)
    if res is None:
        print("balanced")
    else:
        print(f"{res[0]}:{res[1]}: {res[2]}")
        sys.exit(1)

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        assert check("(a[b]{c})") is None
        assert check("(]")[2].startswith("']' closes '('")
        assert check("a)") == (1, 2, "unexpected ')'")
        assert check("x\n  (") == (2, 3, "unclosed '('")
        print("ok")
    else:
        main(sys.argv[1:])
