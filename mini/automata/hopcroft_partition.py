"""Moore-style partition refinement: print equivalence classes of DFA states."""


def classes(states, alphabet, delta, accepting):
    part = {s: (s in accepting) for s in states}
    while True:
        sig = {s: (part[s], tuple(part[delta[(s, c)]] for c in alphabet)) for s in states}
        ids = {}
        new = {s: ids.setdefault(sig[s], len(ids)) for s in states}
        if len(set(new.values())) == len(set(part.values())):
            groups = {}
            for s, g in new.items():
                groups.setdefault(g, []).append(s)
            return sorted(groups.values())
        part = new


if __name__ == "__main__":
    d = {("A", "0"): "B", ("A", "1"): "C", ("B", "0"): "A", ("B", "1"): "D",
         ("C", "0"): "D", ("C", "1"): "C", ("D", "0"): "D", ("D", "1"): "D"}
    print(classes("ABCD", "01", d, {"C", "D"}))
