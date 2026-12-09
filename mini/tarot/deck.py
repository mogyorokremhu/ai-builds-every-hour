"""Build the 78-card tarot deck and draw seeded spreads. Usage: python deck.py [seed] [count]"""
import random
import sys

MAJOR = ["The Fool", "The Magician", "The High Priestess", "The Empress", "The Emperor", "The Hierophant",
         "The Lovers", "The Chariot", "Strength", "The Hermit", "Wheel of Fortune", "Justice", "The Hanged Man",
         "Death", "Temperance", "The Devil", "The Tower", "The Star", "The Moon", "The Sun", "Judgement", "The World"]
SUITS = ["Wands", "Cups", "Swords", "Pentacles"]
RANKS = ["Ace"] + [str(n) for n in range(2, 11)] + ["Page", "Knight", "Queen", "King"]


def build_deck() -> list[str]:
    """Return all 78 cards in canonical order."""
    return MAJOR + [f"{r} of {s}" for s in SUITS for r in RANKS]


def draw(seed: str, count: int) -> list[tuple[str, bool]]:
    """Draw `count` cards; each is (name, reversed). Same seed -> same draw."""
    rng = random.Random(seed)
    deck = build_deck()
    rng.shuffle(deck)
    return [(c, rng.random() < 0.3) for c in deck[:count]]


if __name__ == "__main__":
    seed = sys.argv[1] if len(sys.argv) > 1 else "today"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    assert len(build_deck()) == 78 and len(set(build_deck())) == 78
    for i, (c, rev) in enumerate(draw(seed, n), 1):
        print(f"{i}. {c}{' (reversed)' if rev else ''}")
