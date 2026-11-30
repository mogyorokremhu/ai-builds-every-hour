"""Subset construction: turn a regex's NFA into a DFA and count its states."""
from thompson_nfa import build, to_postfix, _closure


def to_dfa(pattern: str, alphabet: str):
    """Return (start_id, transitions{(id,ch):id}, accepting_ids)."""
    start, accept = build(to_postfix(pattern))

    def key(states):
        return frozenset(id(s) for s in states)

    first = _closure([start])
    ids = {key(first): 0}
    sets = [first]
    trans, accepting = {}, set()
    i = 0
    while i < len(sets):
        cur = sets[i]
        if any(s is accept for s in cur):
            accepting.add(i)
        for ch in alphabet:
            nxt = [s.out1 for s in cur if s.label is not None and s.label != "\x00accept" and (s.label == "." or s.label == ch)]
            if not nxt:
                continue
            c = _closure(nxt)
            k = key(c)
            if k not in ids:
                ids[k] = len(sets)
                sets.append(c)
            trans[(i, ch)] = ids[k]
        i += 1
    return 0, trans, accepting


def dfa_match(dfa, text: str) -> bool:
    state, trans, accepting = dfa
    for ch in text:
        state = trans.get((state, ch))
        if state is None:
            return False
    return state in accepting


if __name__ == "__main__":
    dfa = to_dfa("(a|b)*abb", "ab")
    print("states:", len({0} | set(dfa[1].values())), "accepting:", sorted(dfa[2]))
    for t, want in [("abb", True), ("aabb", True), ("babb", True), ("ab", False), ("abba", False)]:
        assert dfa_match(dfa, t) == want, t
    print("ok")
