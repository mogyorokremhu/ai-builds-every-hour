"""Fantasy mushroom names with edibility notes. Usage: python mushroom_name.py [count] [seed]"""
import random
import sys

COLOR = ["Ashen", "Amber", "Violet", "Pale", "Scarlet", "Moss", "Ivory", "Smoky"]
FORM = ["Cap", "Bell", "Parasol", "Trumpet", "Puffball", "Shelf", "Morel", "Brain"]
TRAIT = ["Whisper", "Ember", "Hollow", "Twilight", "Thistle", "Lantern"]
NOTE = ["tastes of hazelnut", "glows faintly at night", "do not eat", "good in stew", "smells of rain", "makes you hiccup"]


def mushroom(rng: random.Random) -> str:
    return f"{rng.choice(COLOR)} {rng.choice(TRAIT)} {rng.choice(FORM)} ({rng.choice(NOTE)})"


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(n):
        print(mushroom(rng))
