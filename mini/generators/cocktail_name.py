"""Cocktail name + recipe generator. Usage: python cocktail_name.py [count] [seed]"""
import random
import sys

BASE = ["gin", "rum", "tequila", "whiskey", "vodka"]
MIX = ["lime", "honey", "ginger", "elderflower", "grapefruit", "mint"]
NAMES = ["Velvet", "Midnight", "Copper", "Sunset", "Paper", "Garden"]
KIND = ["Fizz", "Sour", "Smash", "Collins", "Spritz"]


def cocktail(rng: random.Random) -> str:
    b, m = rng.choice(BASE), rng.choice(MIX)
    return f"{rng.choice(NAMES)} {rng.choice(KIND)}: 2 oz {b}, 1 oz {m}, 3 dashes bitters"


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(n):
        print(cocktail(rng))
