"""Yahtzee odds: Monte-Carlo chance of rolling a Yahtzee within three rolls.

Strategy: after each roll, keep the most common face and re-roll the rest.
"""
import random
from collections import Counter


def play_turn(rng: random.Random) -> bool:
    dice = [rng.randint(1, 6) for _ in range(5)]
    for _ in range(2):
        face, count = Counter(dice).most_common(1)[0]
        if count == 5:
            return True
        dice = [face] * count + [rng.randint(1, 6) for _ in range(5 - count)]
    return len(set(dice)) == 1


def main(trials: int = 200_000, seed: int = 7) -> None:
    rng = random.Random(seed)
    hits = sum(play_turn(rng) for _ in range(trials))
    print(f"Yahtzee in 3 rolls: {hits / trials:.4%} over {trials} turns (theory ~4.6%)")


if __name__ == "__main__":
    main()
