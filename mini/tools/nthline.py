#!/usr/bin/env python3
"""nthline - print every Nth line (optionally offset): `nthline.py N [-o OFFSET] [file]`. `--selftest` runs checks."""
import sys

def every_nth(lines, n, offset=0):
    """Yield lines whose 0-based index i satisfies i % n == offset."""
    if n < 1:
        raise ValueError("N must be >= 1")
    for i, line in enumerate(lines):
        if i % n == offset % n:
            yield line

def main(argv):
    if not argv:
        sys.exit("usage: nthline.py N [-o OFFSET] [file]")
    n = int(argv[0])
    rest = argv[1:]
    offset = 0
    if "-o" in rest:
        i = rest.index("-o")
        offset = int(rest[i + 1])
        rest = rest[:i] + rest[i + 2:]
    src = open(rest[0]) if rest else sys.stdin
    for line in every_nth(src, n, offset):
        sys.stdout.write(line)

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        data = list("abcdefg")
        assert list(every_nth(data, 3)) == ["a", "d", "g"]
        assert list(every_nth(data, 3, 1)) == ["b", "e"]
        assert list(every_nth(data, 1)) == data
        print("ok")
    else:
        main(sys.argv[1:])
