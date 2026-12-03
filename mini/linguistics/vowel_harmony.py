"""Hungarian-style vowel harmony: pick the suffix variant matching a word's vowels."""
import sys

BACK = set("aáoóuú")
FRONT_UNROUNDED = set("eéií")
FRONT_ROUNDED = set("öőüű")


def harmony(word: str) -> str:
    """Return 'back', 'front-unrounded' or 'front-rounded' (by last harmonic vowel)."""
    for ch in reversed(word.lower()):
        if ch in BACK:
            return "back"
        if ch in FRONT_ROUNDED:
            return "front-rounded"
        if ch in FRONT_UNROUNDED:
            # words with only i/í/é/e and no back vowel are front
            return "back" if any(c in BACK for c in word.lower()) else "front-unrounded"
    return "unknown"


def inessive(word: str) -> str:
    """Add -ban/-ben ('in')."""
    return word + ("ban" if harmony(word) == "back" else "ben")


def dative(word: str) -> str:
    """Add -nak/-nek ('to')."""
    return word + ("nak" if harmony(word) == "back" else "nek")


if __name__ == "__main__":
    for w in (sys.argv[1:] or ["ház", "kert", "város", "könyv", "híd"]):
        print(f"{w}: {harmony(w)}, {inessive(w)}, {dative(w)}")
