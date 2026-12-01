"""Wizard spell name generator: python spell_name.py [count] [seed]"""
import random
import sys

OWNERS = ["Aldric's", "Mordai's", "Zelara's", "Vex's", "Orin's", "Thessaly's"]
EFFECTS = ["Searing", "Whispering", "Gravitic", "Frostbound", "Phantom", "Thunderous", "Verdant"]
FORMS = ["Orb", "Cascade", "Veil", "Lance", "Chorus", "Snare", "Bloom"]


def spell(rng: random.Random) -> str:
    return f"{rng.choice(OWNERS)} {rng.choice(EFFECTS)} {rng.choice(FORMS)}"


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(count):
        print(spell(rng))
