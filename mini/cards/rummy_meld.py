"""Find the best meld split of a rummy hand (sets and runs) minimising deadwood."""
from itertools import combinations

RANKS = "A23456789TJQK"


def parse(s):
    return [(RANKS.index(c[0]), c[1]) for c in s.split()]


def melds(hand):
    out = []
    for n in (3, 4):
        for c in combinations(range(len(hand)), n):
            cs = [hand[i] for i in c]
            if len({r for r, _ in cs}) == 1:
                out.append(frozenset(c))
            elif len({s for _, s in cs}) == 1:
                rs = sorted(r for r, _ in cs)
                if all(b - a == 1 for a, b in zip(rs, rs[1:])):
                    out.append(frozenset(c))
    return out


def val(c):
    return min(c[0] + 1, 10)


def best(hand):
    ms = melds(hand)
    top = (sum(map(val, hand)), [])

    def go(used, chosen, start):
        nonlocal top
        dead = sum(val(hand[i]) for i in range(len(hand)) if i not in used)
        if dead < top[0]:
            top = (dead, list(chosen))
        for k in range(start, len(ms)):
            if not (ms[k] & used):
                go(used | ms[k], chosen + [ms[k]], k + 1)

    go(frozenset(), [], 0)
    return top


if __name__ == "__main__":
    h = parse("AH 2H 3H 7S 7D 7C 9C TC JC KD")
    d, ch = best(h)
    print("deadwood", d)
    for m in ch:
        print(" meld:", [RANKS[h[i][0]] + h[i][1] for i in sorted(m)])
