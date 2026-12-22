"""NFA concatenation: accept words w1+w2 with w1 in L(A) and w2 in L(B), via epsilon links."""
EPS = ""


def concat(a: dict, b: dict) -> dict:
    """Each NFA: {'start': s, 'accept': set, 'delta': {(state, sym): set}}. States are renamed apart."""
    ra = {s: f"a{s}" for s in _states(a)}
    rb = {s: f"b{s}" for s in _states(b)}
    delta: dict = {}
    for (s, c), ts in a["delta"].items():
        delta.setdefault((ra[s], c), set()).update(ra[t] for t in ts)
    for (s, c), ts in b["delta"].items():
        delta.setdefault((rb[s], c), set()).update(rb[t] for t in ts)
    for f in a["accept"]:
        delta.setdefault((ra[f], EPS), set()).add(rb[b["start"]])
    return {"start": ra[a["start"]], "accept": {rb[f] for f in b["accept"]}, "delta": delta}


def _states(n: dict) -> set:
    out = {n["start"], *n["accept"]}
    for (s, _), ts in n["delta"].items():
        out.add(s)
        out.update(ts)
    return out


def _closure(n: dict, states: set) -> set:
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
            nxt.update(n["delta"].get((s, ch), ()))
        cur = _closure(n, nxt)
    return bool(cur & n["accept"])


if __name__ == "__main__":
    A = {"start": 0, "accept": {1}, "delta": {(0, "a"): {0, 1}}}  # a+
    B = {"start": 0, "accept": {1}, "delta": {(0, "b"): {1}, (1, "b"): {1}}}  # b+
    C = concat(A, B)
    for w in ["ab", "aabbb", "a", "b", "ba", ""]:
        print(repr(w), accepts(C, w))
    assert accepts(C, "aabb") and not accepts(C, "ba") and not accepts(C, "a")
    print("ok")
