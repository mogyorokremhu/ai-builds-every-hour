"""Count every pair of Major Arcana you can draw and list the pairs whose numbers sum to 21.

Usage: python card_pairs.py
"""
from itertools import combinations

NAMES = ["Fool", "Magician", "High Priestess", "Empress", "Emperor", "Hierophant", "Lovers",
         "Chariot", "Strength", "Hermit", "Wheel of Fortune", "Justice", "Hanged Man", "Death",
         "Temperance", "Devil", "Tower", "Star", "Moon", "Sun", "Judgement", "World"]


def pairs_summing(target: int) -> list[tuple[str, str]]:
    return [(NAMES[a], NAMES[b]) for a, b in combinations(range(len(NAMES)), 2) if a + b == target]


if __name__ == "__main__":
    total = len(list(combinations(NAMES, 2)))
    print(f"{total} possible pairs")
    for a, b in pairs_summing(21):
        print(f"  {a} + {b}")
