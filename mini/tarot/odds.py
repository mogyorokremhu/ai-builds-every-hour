"""Monte Carlo odds of drawing particular tarot cards. Usage: python odds.py [trials]"""
import random
import sys
from deck import build_deck, MAJOR


def simulate(trials: int, hand: int = 3, seed: int = 1) -> dict[str, float]:
    rng = random.Random(seed)
    deck = build_deck()
    majors = set(MAJOR)
    at_least_one = all_major = 0
    for _ in range(trials):
        cards = rng.sample(deck, hand)
        k = sum(c in majors for c in cards)
        at_least_one += k > 0
        all_major += k == hand
    return {"at least one major": at_least_one / trials, "all major": all_major / trials}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    for k, v in simulate(n).items():
        print(f"{k}: {v:.3f}")
    print("exact at least one:", round(1 - (56 / 78) * (55 / 77) * (54 / 76), 3))
