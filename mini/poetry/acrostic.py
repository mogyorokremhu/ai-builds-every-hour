"""Acrostic poem builder: each line starts with a letter of the given word.

Picks words from a small themed vocabulary; deterministic with --seed.
Usage: python acrostic.py MOONLIGHT [seed]
"""
import random
import sys

VOCAB = {
    "a": ["amber", "ancient", "afloat"], "b": ["bright", "burning", "breathing"],
    "c": ["calm", "crimson", "curling"], "d": ["dreaming", "distant", "drifting"],
    "e": ["endless", "echoing", "evening"], "f": ["fading", "gentle fog", "flickering"],
    "g": ["golden", "glowing", "gliding"], "h": ["hushed", "hollow", "homeward"],
    "i": ["silver ice", "inky", "indigo"], "j": ["jade", "journeying", "joyful"],
    "k": ["kindled", "keen", "kissed"], "l": ["luminous", "lingering", "lonely"],
    "m": ["misty", "mellow", "moving"], "n": ["night-blue", "newborn", "narrow"],
    "o": ["open", "opal", "outward"], "p": ["pale", "patient", "poised"],
    "q": ["quiet", "quivering", "quick"], "r": ["rippling", "restless", "rose-lit"],
    "s": ["soft", "silent", "shimmering"], "t": ["tender", "twilight", "trembling"],
    "u": ["unfolding", "under-sky", "umber"], "v": ["velvet", "vast", "vanishing"],
    "w": ["whispering", "wandering", "winter"], "x": ["xenial", "x-ray bright", "xylem green"],
    "y": ["yearning", "yellow", "young"], "z": ["zephyr", "zenith", "zealous"],
}
ENDINGS = ["light", "wind", "tide", "dream", "shore", "song"]


def acrostic(word: str, rng: random.Random) -> list[str]:
    lines = []
    for ch in word.lower():
        if ch in VOCAB:
            lines.append(f"{rng.choice(VOCAB[ch]).capitalize()} {rng.choice(ENDINGS)}")
    return lines


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "MOONLIGHT"
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    print("\n".join(acrostic(w, rng)))
