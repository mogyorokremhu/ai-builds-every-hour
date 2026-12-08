"""Count accepted words per length for a DFA via dynamic programming (no enumeration)."""

# DFA over {a,b} accepting words that contain "ab" as a substring.
STATES = {0, 1, 2}
DELTA = {
    (0, "a"): 1, (0, "b"): 0,
    (1, "a"): 1, (1, "b"): 2,
    (2, "a"): 2, (2, "b"): 2,
}
START, ACCEPT = 0, {2}


def count_by_length(max_len: int) -> list[int]:
    """counts[n] = number of accepted words of length n."""
    dist = {s: 0 for s in STATES}
    dist[START] = 1
    counts = []
    for _ in range(max_len + 1):
        counts.append(sum(dist[s] for s in ACCEPT))
        nxt = {s: 0 for s in STATES}
        for (s, _c), t in DELTA.items():
            nxt[t] += dist[s]
        dist = nxt
    return counts


if __name__ == "__main__":
    for n, c in enumerate(count_by_length(10)):
        print(f"length {n:2}: {c:5} accepted of {2 ** n}")
