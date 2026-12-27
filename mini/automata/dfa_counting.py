"""Count accepted strings of each length by dynamic programming over a DFA."""


def count_accepted(delta, alphabet, start, accepting, max_len):
    cur = {start: 1}
    out = []
    for _ in range(max_len + 1):
        out.append(sum(n for s, n in cur.items() if s in accepting))
        nxt = {}
        for s, n in cur.items():
            for c in alphabet:
                t = delta[(s, c)]
                nxt[t] = nxt.get(t, 0) + n
        cur = nxt
    return out


if __name__ == "__main__":
    # No two consecutive 1s -> Fibonacci counts.
    d = {("a", "0"): "a", ("a", "1"): "b", ("b", "0"): "a", ("b", "1"): "dead",
         ("dead", "0"): "dead", ("dead", "1"): "dead"}
    print(count_accepted(d, "01", "a", {"a", "b"}, 10))
