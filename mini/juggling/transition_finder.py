"""Find a short transition (<=2 throws) between two siteswaps via state graph."""
import sys
from itertools import product


def state(s: str, rounds: int = 3):
    t = [int(c) for c in s]
    h = max(t)
    st = [0] * h
    for b in range(len(t) * rounds):
        th = t[b % len(t)]
        st = st[1:] + [0]
        if th:
            st[th - 1] = 1
    return tuple(st[:h])


def transitions(a: str, b: str, maxh: int = 7):
    sa, sb = state(a), state(b)
    n = max(len(sa), len(sb))
    sa += (0,) * (n - len(sa)); sb += (0,) * (n - len(sb))
    for L in (0, 1, 2):
        for seq in product(range(maxh + 1), repeat=L):
            st = list(sa); ok = True
            for th in seq:
                cur = st[0]; st = st[1:] + [0]
                if cur == 0 and th != 0: pass
                if cur == 1 and th == 0 or (cur == 0 and th):
                    ok = ok and cur == 1 or th == 0
                if th:
                    if th > n or st[th - 1]: ok = False; break
                    st[th - 1] = 1
            if ok and tuple(st) == sb:
                return seq
    return None


if __name__ == "__main__":
    a, b = (sys.argv + ["3", "441"])[1:3]
    print(a, "->", b, ":", transitions(a, b))
