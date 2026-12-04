"""Check a multiplex siteswap like [34]12 for validity and ball count."""
import re
import sys


def parse(s: str):
    beats, i = [], 0
    while i < len(s):
        if s[i] == "[":
            j = s.index("]", i)
            beats.append([int(c, 36) if not c.isdigit() else int(c) for c in s[i + 1:j]])
            i = j + 1
        else:
            beats.append([int(s[i])] if s[i].isdigit() else [ord(s[i]) - 87])
            i += 1
    return beats


def check(s: str):
    beats = parse(s)
    n = len(beats)
    landings = [0] * n
    for b, throws in enumerate(beats):
        for t in throws:
            if t:
                landings[(b + t) % n] += 1
    ok = all(landings[b] == len([t for t in beats[b] if t]) or (not beats[b][0] and landings[b] == 0)
             for b in range(n))
    balls = sum(sum(t) for t in beats) / n
    return ok, balls


if __name__ == "__main__":
    for pat in sys.argv[1:] or ["[34]12", "[43]1", "531", "[32]"]:
        ok, balls = check(pat)
        print(f"{pat:10} valid={ok} balls={balls:g}")
