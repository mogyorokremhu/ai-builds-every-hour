"""Eertree: counts distinct palindromic substrings online (also returns per-node occurrence counts)."""


def eertree(s: str) -> tuple[int, list[int]]:
    # nodes 0: len -1 root, 1: len 0 root
    length = [-1, 0]
    link = [0, 0]
    nxt: list[dict[str, int]] = [{}, {}]
    occ = [0, 0]
    last = 1
    for i, ch in enumerate(s):
        cur = last
        while not (i - length[cur] - 1 >= 0 and s[i - length[cur] - 1] == ch):
            cur = link[cur]
        if ch in nxt[cur]:
            last = nxt[cur][ch]
        else:
            length.append(length[cur] + 2)
            nxt.append({})
            occ.append(0)
            node = len(length) - 1
            if length[node] == 1:
                link.append(1)
            else:
                p = link[cur]
                while not (i - length[p] - 1 >= 0 and s[i - length[p] - 1] == ch):
                    p = link[p]
                link.append(nxt[p][ch])
            nxt[cur][ch] = node
            last = node
        occ[last] += 1
    for v in range(len(length) - 1, 1, -1):
        occ[link[v]] += occ[v]
    return len(length) - 2, occ[2:]


if __name__ == "__main__":
    n, _ = eertree("abacaba")
    assert n == 7, n
    assert eertree("aaaa")[0] == 4
    assert eertree("abc")[0] == 3
    print(n)
