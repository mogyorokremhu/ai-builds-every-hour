"""Five-card poker hand probabilities: exact counts vs. simulated deals."""
import random
from collections import Counter
from math import comb


def exact_pair() -> float:
    """Exactly one pair (and nothing better)."""
    return 13 * comb(4, 2) * comb(12, 3) * 4**3 / comb(52, 5)


def exact_flush() -> float:
    """Any flush including straight flushes."""
    return 4 * comb(13, 5) / comb(52, 5)


def simulate(trials: int = 200000, seed: int = 21):
    rng = random.Random(seed)
    deck = [(r, s) for r in range(13) for s in range(4)]
    pair = flush = 0
    for _ in range(trials):
        hand = rng.sample(deck, 5)
        ranks = sorted(Counter(r for r, _ in hand).values())
        pair += ranks == [1, 1, 1, 2]
        flush += len({s for _, s in hand}) == 1
    return pair / trials, flush / trials


if __name__ == "__main__":
    p, f = simulate()
    print(f"one pair: exact {exact_pair():.4f}, simulated {p:.4f}")
    print(f"flush:    exact {exact_flush():.5f}, simulated {f:.5f}")
    assert abs(exact_pair() - 0.4226) < 0.0001 and abs(p - exact_pair()) < 0.01
    assert abs(f - exact_flush()) < 0.002
    print("ok")
