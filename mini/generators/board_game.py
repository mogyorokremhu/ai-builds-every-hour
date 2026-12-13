"""Board game pitch generator. Usage: python board_game.py [count] [seed]"""
import random
import sys

THEME = ["lighthouse keepers", "rival bakers", "space pirates", "tiny wizards", "train robbers", "beekeepers"]
MECH = ["worker placement", "set collection", "deck building", "bluffing", "area control", "dice drafting"]
PLAYERS = ["2", "2-4", "3-5", "1-4"]


def pitch(rng: random.Random) -> str:
    return (f"A {rng.choice(MECH)} game about {rng.choice(THEME)} "
            f"for {rng.choice(PLAYERS)} players, {rng.choice((20, 30, 45, 60, 90))} minutes.")


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    for _ in range(n):
        print(pitch(rng))
