"""RPG stat roller: 4d6-drop-lowest, point-buy preview and class suggestion. Usage: python rpg_stat_roll.py [seed]"""
import random
import sys

STATS = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
CLASSES = {"STR": "Fighter", "DEX": "Rogue", "CON": "Barbarian", "INT": "Wizard", "WIS": "Cleric", "CHA": "Bard"}


def roll_stat(rng: random.Random) -> int:
    dice = sorted(rng.randint(1, 6) for _ in range(4))
    return sum(dice[1:])


def modifier(score: int) -> int:
    return (score - 10) // 2


def main() -> None:
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else None)
    scores = {s: roll_stat(rng) for s in STATS}
    for s, v in scores.items():
        print(f"{s}: {v:2d} ({modifier(v):+d})")
    best = max(scores, key=scores.get)
    print(f"Suggested class: {CLASSES[best]}")


if __name__ == "__main__":
    main()
