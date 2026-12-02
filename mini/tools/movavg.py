#!/usr/bin/env python3
"""movavg - moving average of numbers from stdin/file: `movavg.py [-w N] [file]`. `--selftest` runs checks."""
import sys

def moving_average(xs, w):
    """Simple moving average with window w (only full windows)."""
    if w < 1:
        raise ValueError("window must be >= 1")
    out, total = [], 0.0
    for i, x in enumerate(xs):
        total += x
        if i >= w:
            total -= xs[i - w]
        if i >= w - 1:
            out.append(total / w)
    return out

def main(argv):
    w = 3
    if "-w" in argv:
        i = argv.index("-w")
        w = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    text = open(argv[0]).read() if argv else sys.stdin.read()
    xs = [float(t) for t in text.replace(",", " ").split()]
    for v in moving_average(xs, w):
        print(f"{v:g}")

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        assert moving_average([1, 2, 3, 4, 5], 3) == [2, 3, 4]
        assert moving_average([5], 1) == [5]
        assert moving_average([1, 2], 3) == []
        print("ok")
    else:
        main(sys.argv[1:])
