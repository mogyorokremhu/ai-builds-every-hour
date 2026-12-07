"""Firework colours from metal salts, with a simple colour-palette picker."""
import random

SALTS = {
    "strontium": ("red", 650),
    "calcium": ("orange", 600),
    "sodium": ("yellow", 589),
    "barium": ("green", 520),
    "copper": ("blue", 450),
    "lithium": ("crimson", 670),
    "titanium": ("white", 0),
}


def palette(n: int, seed: int = 1):
    """Pick n distinct salts for a multi-colour shell."""
    rng = random.Random(seed)
    return rng.sample(sorted(SALTS), min(n, len(SALTS)))


def main() -> None:
    for metal, (colour, nm) in SALTS.items():
        print(f"{metal:10s} {colour:8s} ~{nm or 'broadband'} nm")
    print("3-colour shell:", [SALTS[m][0] for m in palette(3)])


if __name__ == "__main__":
    main()
