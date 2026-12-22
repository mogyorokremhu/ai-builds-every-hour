"""Shortest accepted word of a DFA by breadth-first search (None if the language is empty)."""
from collections import deque


def shortest_word(start, accept: set, delta: dict, alphabet: str):
    """delta: {(state, symbol): state}. Returns the lexicographically smallest shortest word."""
    q = deque([(start, "")])
    seen = {start}
    while q:
        s, w = q.popleft()
        if s in accept:
            return w
        for c in sorted(alphabet):
            t = delta.get((s, c))
            if t is not None and t not in seen:
                seen.add(t)
                q.append((t, w + c))
    return None


if __name__ == "__main__":
    # binary strings with value divisible by 3 and at least one '1'... plain mod-3 machine
    d = {(r, c): (r * 2 + int(c)) % 3 for r in range(3) for c in "01"}
    assert shortest_word(0, {0}, d, "01") == ""
    # accept only remainder 2 -> shortest is "10"
    assert shortest_word(0, {2}, d, "01") == "10"
    # dead machine
    assert shortest_word(0, {5}, d, "01") is None
    print("shortest word for remainder 2:", shortest_word(0, {2}, d, "01"))
