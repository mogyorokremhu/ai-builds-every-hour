"""Tavern name generator: python tavern_name.py [count] [seed]"""
import random
import sys

ADJ = ["Gilded", "Drunken", "Rusty", "Sleepy", "Crooked", "Silver", "Laughing", "Broken", "Merry", "Dusty"]
NOUN = ["Dragon", "Goblet", "Anvil", "Lantern", "Badger", "Raven", "Barrel", "Crown", "Stag", "Wheel"]
PATTERNS = ["The {a} {n}", "The {n} & {n2}", "The {a} {n} Inn", "{n}'s Rest"]


def tavern(rng: random.Random) -> str:
    n, n2 = rng.sample(NOUN, 2)
    return rng.choice(PATTERNS).format(a=rng.choice(ADJ), n=n, n2=n2)


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(count):
        print(tavern(rng))
