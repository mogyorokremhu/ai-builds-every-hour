"""NFA Kleene star using a fresh start/accept state with epsilon edges (Thompson style)."""
EPS = ""


def star(n: dict) -> dict:
    """NFA: {'start', 'accept': set, 'delta': {(state, sym): set}}."""
    delta = {k: set(v) for k, v in n["delta"].items()}
    new = "S*"
    delta.setdefault((new, EPS), set()).add(n["start"])
    for f in n["accept"]:
        delta.setdefault((f, EPS), set()).add(new)
    return {"start": new, "accept": {new}, "delta": delta}


def _closure(n, states):
    stack, seen = list(states), set(states)
    while stack:
        for t in n["delta"].get((stack.pop(), EPS), ()):
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def accepts(n: dict, word: str) -> bool:
    cur = _closure(n, {n["start"]})
    for ch in word:
        nxt = set()
        for s in cur:
            nxt |= n["delta"].get((s, ch), set())
        cur = _closure(n, nxt)
    return bool(cur & n["accept"])


if __name__ == "__main__":
    ab = {"start": 0, "accept": {2}, "delta": {(0, "a"): {1}, (1, "b"): {2}}}  # exactly "ab"
    s = star(ab)
    good = ["", "ab", "abab", "ababab"]
    bad = ["a", "b", "aba", "ba", "abb"]
    for w in good:
        assert accepts(s, w), w
    for w in bad:
        assert not accepts(s, w), w
    print("(ab)* ok:", good, "accepted;", bad, "rejected")
