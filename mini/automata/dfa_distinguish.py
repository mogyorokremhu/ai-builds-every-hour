"""Find a shortest word distinguishing two DFAs (BFS on the pair graph). Run: python dfa_distinguish.py"""
from collections import deque
from dfa import divisible_by


def distinguish(a, b, alphabet="01"):
    start = (a.start, b.start)
    seen, q = {start}, deque([(start, "")])
    while q:
        (x, y), w = q.popleft()
        if (x in a.accepting) != (y in b.accepting):
            return w
        for ch in alphabet:
            nxt = (a.delta[(x, ch)], b.delta[(y, ch)])
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, w + ch))
    return None


if __name__ == "__main__":
    print("div2 vs div4:", repr(distinguish(divisible_by(2), divisible_by(4))))
    print("div3 vs div3:", distinguish(divisible_by(3), divisible_by(3)))
