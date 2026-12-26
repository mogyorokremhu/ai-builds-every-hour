"""Draw tarot cards with reversals and report how often each orientation appears.

Usage: python reversals.py [count] [seed]
"""
import random
import sys

MAJORS = ["Fool", "Magician", "High Priestess", "Empress", "Emperor", "Hierophant", "Lovers",
          "Chariot", "Strength", "Hermit", "Wheel of Fortune", "Justice", "Hanged Man", "Death",
          "Temperance", "Devil", "Tower", "Star", "Moon", "Sun", "Judgement", "World"]


def draw(n: int, rng: random.Random, p_reversed: float = 0.5) -> list[tuple[str, bool]]:
    """Draw n distinct majors, each reversed with probability p_reversed."""
    cards = rng.sample(MAJORS, n)
    return [(c, rng.random() < p_reversed) for c in cards]


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(sys.argv[2] if len(sys.argv) > 2 else None)
    hand = draw(min(n, len(MAJORS)), rng)
    for card, rev in hand:
        print(f"{card}{' (reversed)' if rev else ''}")
    print(f"{sum(r for _, r in hand)} of {len(hand)} reversed")


if __name__ == "__main__":
    main()
