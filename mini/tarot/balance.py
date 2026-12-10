"""Reading balance: count suits and major arcana in a drawn hand and describe the dominant energy.
Usage: python balance.py [seed] [count]"""
import sys
from collections import Counter

from deck import draw, MAJOR

THEMES = {
    "Wands": "action and ambition", "Cups": "feelings and relationships",
    "Swords": "thought and conflict", "Pentacles": "work and material matters", "Major": "big life lessons",
}


def balance(hand: list[tuple[str, bool]]) -> Counter:
    c: Counter = Counter()
    for card, _ in hand:
        c["Major" if card in MAJOR else card.split(" of ")[-1]] += 1
    return c


def reading(hand: list[tuple[str, bool]]) -> str:
    c = balance(hand)
    top, n = c.most_common(1)[0]
    reversed_n = sum(r for _, r in hand)
    return f"{n}/{len(hand)} cards are {top}: {THEMES[top]}. {reversed_n} reversed."


if __name__ == "__main__":
    seed = sys.argv[1] if len(sys.argv) > 1 else "tarot"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    hand = draw(seed, n)
    for card, rev in hand:
        print(card + (" (reversed)" if rev else ""))
    print(reading(hand))
