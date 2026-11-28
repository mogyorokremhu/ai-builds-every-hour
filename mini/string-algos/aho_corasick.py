"""Aho-Corasick: find many patterns in one pass over the text."""
from collections import deque


def build(patterns: list[str]):
    goto: list[dict[str, int]] = [{}]
    fail = [0]
    out: list[list[str]] = [[]]
    for p in patterns:
        s = 0
        for ch in p:
            if ch not in goto[s]:
                goto.append({})
                fail.append(0)
                out.append([])
                goto[s][ch] = len(goto) - 1
            s = goto[s][ch]
        out[s].append(p)
    q = deque(goto[0].values())
    while q:
        s = q.popleft()
        for ch, t in goto[s].items():
            q.append(t)
            f = fail[s]
            while f and ch not in goto[f]:
                f = fail[f]
            fail[t] = goto[f].get(ch, 0)
            out[t] += out[fail[t]]
    return goto, fail, out


def search(text: str, patterns: list[str]) -> list[tuple[int, str]]:
    """Return (start index, pattern) for every occurrence."""
    goto, fail, out = build(patterns)
    s = 0
    res = []
    for i, ch in enumerate(text):
        while s and ch not in goto[s]:
            s = fail[s]
        s = goto[s].get(ch, 0)
        for p in out[s]:
            res.append((i - len(p) + 1, p))
    return sorted(res)


if __name__ == "__main__":
    r = search("ushers", ["he", "she", "his", "hers"])
    print(r)
    assert r == [(1, "she"), (2, "he"), (2, "hers")]
