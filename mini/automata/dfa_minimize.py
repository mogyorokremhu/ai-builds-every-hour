"""DFA minimisation by partition refinement (Moore's algorithm)."""
from __future__ import annotations


def minimize(states, alphabet, delta, start, accepting):
    """Return (blocks, new_delta, new_start, new_accepting); blocks are frozensets of states.

    Unreachable states are dropped first."""
    reach, stack = {start}, [start]
    while stack:
        s = stack.pop()
        for a in alphabet:
            t = delta[(s, a)]
            if t not in reach:
                reach.add(t)
                stack.append(t)
    part = {s: (s in accepting) for s in reach}
    while True:
        sig = {s: (part[s], tuple(part[delta[(s, a)]] for a in alphabet)) for s in reach}
        ids = {}
        new = {s: ids.setdefault(sig[s], len(ids)) for s in sorted(reach, key=str)}
        if len(set(new.values())) == len(set(part.values())):
            part = new
            break
        part = new
    blocks: dict = {}
    for s, b in part.items():
        blocks.setdefault(b, set()).add(s)
    new_delta = {}
    for s in reach:
        for a in alphabet:
            new_delta[(part[s], a)] = part[delta[(s, a)]]
    return ([frozenset(v) for v in blocks.values()], new_delta, part[start],
            {part[s] for s in reach if s in accepting})


if __name__ == "__main__":
    # Redundant DFA for "binary strings ending in 1" with duplicate states and a dead one.
    d = {("A", "0"): "B", ("A", "1"): "C", ("B", "0"): "A", ("B", "1"): "D",
         ("C", "0"): "B", ("C", "1"): "C", ("D", "0"): "A", ("D", "1"): "C",
         ("X", "0"): "X", ("X", "1"): "X"}
    blocks, nd, ns, na = minimize("ABCDX", "01", d, "A", {"C", "D"})
    print("blocks:", sorted(sorted(b) for b in blocks))
    print("minimal states:", len(blocks))
