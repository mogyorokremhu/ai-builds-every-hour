#!/usr/bin/env python3
"""Parse and format durations: '1h30m' -> 5400 s, 5400 -> '1h 30m'.

usage: duration.py 1h30m 2d 90s          duration.py -f 93784        duration.py --selftest
"""
import re
import sys

UNITS = {"w": 604800, "d": 86400, "h": 3600, "m": 60, "s": 1}

def parse(text):
    """Seconds for strings like '2d4h', '1h 30m', '45s'. Raises ValueError on junk."""
    t = text.replace(" ", "").lower()
    if not t or not re.fullmatch(r"(\d+[wdhms])+", t):
        raise ValueError(f"bad duration: {text!r}")
    return sum(int(n) * UNITS[u] for n, u in re.findall(r"(\d+)([wdhms])", t))

def fmt(seconds):
    if seconds == 0:
        return "0s"
    parts = []
    for u, size in UNITS.items():
        n, seconds = divmod(seconds, size)
        if n:
            parts.append(f"{n}{u}")
    return " ".join(parts)

def selftest():
    assert parse("1h30m") == 5400 and parse("2d 4h") == 187200 and parse("1w") == 604800
    assert fmt(93784) == "1d 2h 3m 4s" and fmt(0) == "0s"
    for s in (0, 59, 3600, 123456):
        assert parse(fmt(s).replace(" ", "")) == s if s else True
    for bad in ("", "h", "5", "1x"):
        try:
            parse(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print("ok")

def main(argv):
    if argv[:1] == ["--selftest"]:
        return selftest()
    if argv[:1] == ["-f"]:
        for a in argv[1:]:
            print(fmt(int(a)))
        return
    for a in argv:
        print(f"{a} = {parse(a)} s")

if __name__ == "__main__":
    main(sys.argv[1:])
