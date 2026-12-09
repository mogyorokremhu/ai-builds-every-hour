"""Starship name generator. Usage: python ship_name.py [count] [seed]"""
import random
import sys

PREFIX = ["ISS", "RSV", "CSV", "FTS"]
ADJ = ["Restless", "Gilded", "Quiet", "Stubborn", "Wandering", "Lucky", "Hollow", "Bright"]
NOUN = ["Heron", "Lantern", "Comet", "Meridian", "Sparrow", "Anvil", "Orchard", "Tide"]


def ship_name(rng: random.Random) -> str:
    return f"{rng.choice(PREFIX)} {rng.choice(ADJ)} {rng.choice(NOUN)}"


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(n):
        print(ship_name(rng))
