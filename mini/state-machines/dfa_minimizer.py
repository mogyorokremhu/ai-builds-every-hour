"""DFA minimization by partition refinement (Moore's algorithm)."""


def minimize(states, alphabet, delta, start, accepting):
    """Return (num_classes, class_of) for the reachable part of the DFA."""
    reach, stack = {start}, [start]
    while stack:
        s = stack.pop()
        for a in alphabet:
            t = delta[s, a]
            if t not in reach:
                reach.add(t)
                stack.append(t)
    cls = {s: (s in accepting) for s in reach}
    while True:
        sig = {s: (cls[s], tuple(cls[delta[s, a]] for a in alphabet)) for s in reach}
        ids = {v: i for i, v in enumerate(sorted(set(sig.values()), key=repr))}
        new = {s: ids[sig[s]] for s in reach}
        if len(set(new.values())) == len(set(cls.values())):
            return len(set(new.values())), new
        cls = new


if __name__ == "__main__":
    # strings over {a,b} with even number of a's, redundantly encoded with 4 states
    S = [0, 1, 2, 3]
    d = {(0, "a"): 1, (0, "b"): 2, (1, "a"): 0, (1, "b"): 3,
         (2, "a"): 3, (2, "b"): 0, (3, "a"): 2, (3, "b"): 1}
    n, c = minimize(S, "ab", d, 0, {0, 2})
    print("minimal states:", n, c)
