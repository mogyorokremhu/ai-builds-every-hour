"""How far does a random cut move a card? Simulates cuts of a 52-card deck and reports displacement."""
import random
from collections import Counter


def cut(deck: list, k: int) -> list:
    return deck[k:] + deck[:k]


def simulate(trials: int = 20000, seed: int = 1) -> Counter:
    rng = random.Random(seed)
    deck = list(range(52))
    moved = Counter()
    for _ in range(trials):
        k = rng.randint(1, 51)
        new = cut(deck, k)
        moved[new.index(0)] += 1
    return moved


if __name__ == "__main__":
    c = simulate()
    print("cards stay in cyclic order after any cut: ", all(cut(list(range(52)), k)[1:] == [(cut(list(range(52)), k)[0] + i) % 52 for i in range(1, 52)] for k in range(52)))
    print("position of the original top card after random cuts (should be ~uniform 1..51):")
    for pos in (1, 13, 26, 39, 51):
        print(f"  pos {pos:>2}: {c[pos]}")
    print(f"  stays on top: {c[0]}")
