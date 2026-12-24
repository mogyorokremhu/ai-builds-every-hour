"""Count the strings of length n matched by a DFA (dynamic programming), cross-checked by brute force."""
import itertools
import re

# DFA for "binary strings with no two consecutive 1s": states 0 (last was 0/start), 1 (last was 1)
DELTA = {(0, "0"): 0, (0, "1"): 1, (1, "0"): 0}
ACCEPT = {0, 1}


def count(n: int) -> int:
    ways = {0: 1}
    for _ in range(n):
        nxt: dict[int, int] = {}
        for s, w in ways.items():
            for c in "01":
                t = DELTA.get((s, c))
                if t is not None:
                    nxt[t] = nxt.get(t, 0) + w
        ways = nxt
    return sum(w for s, w in ways.items() if s in ACCEPT)


if __name__ == "__main__":
    pat = re.compile(r"(?!.*11)[01]*")
    for n in range(0, 13):
        brute = sum(1 for t in itertools.product("01", repeat=n) if pat.fullmatch("".join(t)))
        assert brute == count(n), n
        print(n, count(n))
    print("matches Fibonacci; brute force agrees")
