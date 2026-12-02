"""Farkle scoring: score a roll of six (or fewer) dice with the common rules."""
import random
import sys
from collections import Counter


def score(dice: list[int]) -> int:
    """Score a Farkle roll: singles 1=100/5=50, triples, 4/5/6-of-a-kind, straight, three pairs."""
    c = Counter(dice)
    if len(dice) == 6:
        if sorted(dice) == [1, 2, 3, 4, 5, 6]:
            return 1500
        if sorted(c.values()) == [2, 2, 2]:
            return 1500
    total = 0
    for face, n in c.items():
        if n >= 3:
            base = 1000 if face == 1 else face * 100
            total += base * (2 ** (n - 3))
        else:
            if face == 1:
                total += 100 * n
            elif face == 5:
                total += 50 * n
    return total


def farkle_probability(n: int, trials: int = 100000) -> float:
    """Estimate the chance that a roll of n dice scores nothing."""
    bust = sum(1 for _ in range(trials) if score([random.randint(1, 6) for _ in range(n)]) == 0)
    return bust / trials


def main() -> None:
    if len(sys.argv) > 1:
        dice = [int(x) for x in sys.argv[1:]]
        print(f"{dice} -> {score(dice)}")
        return
    for n in range(1, 7):
        print(f"{n} dice: bust chance ~ {farkle_probability(n):.3f}")


if __name__ == "__main__":
    main()
