"""Trace the set of live NFA states after each input symbol. Run: python nfa_accepts_trace.py"""


def trace(delta, start, accepting, word):
    cur = {start}
    steps = [sorted(cur)]
    for ch in word:
        cur = {t for s in cur for t in delta.get((s, ch), ())}
        steps.append(sorted(cur))
    return steps, bool(cur & accepting)


if __name__ == "__main__":
    # strings over {a,b} whose second-to-last symbol is 'a'
    delta = {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "a"): {2}, (1, "b"): {2}}
    for w in ["baa", "abb", "bb"]:
        steps, ok = trace(delta, 0, {2}, w)
        print(w, steps, "accept" if ok else "reject")
