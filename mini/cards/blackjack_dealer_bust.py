"""Exact dealer bust probabilities by up-card, dealer stands on all 17s (infinite deck)."""
from functools import lru_cache

P = {v: 1 / 13 for v in range(1, 10)}
P[10] = 4 / 13


@lru_cache(maxsize=None)
def final(total: int, soft: bool) -> tuple:
    """Distribution over outcomes (17..21, 'bust') as a tuple of (outcome, prob)."""
    if total > 21 and soft:
        return final(total - 10, False)
    if total > 21:
        return (("bust", 1.0),)
    if total >= 17:
        return ((total, 1.0),)
    out: dict = {}
    for v, p in P.items():
        nt, ns = total + v, soft
        if v == 1 and not soft and nt + 10 <= 21:
            nt, ns = nt + 10, True
        for k, q in final(nt, ns):
            out[k] = out.get(k, 0) + p * q
    return tuple(out.items())


def upcard_dist(card: int) -> dict:
    return dict(final(card + 10, True) if card == 1 else final(card, False))


if __name__ == "__main__":
    for c in list(range(2, 11)) + [1]:
        d = upcard_dist(c)
        label = "A" if c == 1 else str(c)
        print(f"{label:>2}: bust {d.get('bust', 0):6.2%}  " + " ".join(f"{k}:{d.get(k, 0):.3f}" for k in range(17, 22)))
