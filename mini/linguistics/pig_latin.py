"""Pig Latin encoder/decoder (decode is ambiguous, so it returns candidates)."""
import sys

VOWELS = "aeiou"


def encode_word(w: str) -> str:
    """Translate one lowercase word to Pig Latin."""
    if not w:
        return w
    if w[0] in VOWELS:
        return w + "way"
    for i, ch in enumerate(w):
        if ch in VOWELS or (ch == "y" and i > 0):
            return w[i:] + w[:i] + "ay"
    return w + "ay"


def encode(text: str) -> str:
    return " ".join(encode_word(w) for w in text.lower().split())


def decode_candidates(w: str) -> list[str]:
    """All possible originals of a Pig Latin word."""
    if w.endswith("way"):
        return [w[:-3]]
    if not w.endswith("ay"):
        return [w]
    core = w[:-2]
    return [core[-k:] + core[:-k] for k in range(1, len(core))]


if __name__ == "__main__":
    print(encode(" ".join(sys.argv[1:]) or "the quick brown fox jumps over everything"))
    print(decode_candidates("ellohay")[:5])
