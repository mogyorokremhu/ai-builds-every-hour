"""Typebar jams: chance that neighbouring typebars collide when typed in quick succession."""
import random

# Basket positions of typebars for common letters on a QWERTY machine (approximate arc order).
ARC = {c: i for i, c in enumerate("qwertyuiopasdfghjklzxcvbnm")}


def adjacent(a: str, b: str) -> bool:
    """True when two letters sit within two slots of each other in the typebar basket."""
    return a != b and abs(ARC[a] - ARC[b]) <= 2


def jam_rate(text: str, window: int = 1) -> float:
    """Fraction of consecutive letter pairs that are adjacent bars (rough jam risk)."""
    letters = [c for c in text.lower() if c in ARC]
    pairs = list(zip(letters, letters[window:]))
    return sum(adjacent(a, b) for a, b in pairs) / len(pairs) if pairs else 0.0


if __name__ == "__main__":
    random.seed(1)
    samples = {
        "english": "the quick brown fox jumps over the lazy dog",
        "random": "".join(random.choice("qwertyuiopasdfghjklzxcvbnm") for _ in range(43)),
        "worst": "qwertyuiopasdfghjkl",
    }
    for name, t in samples.items():
        print(f"{name:8s} jam risk {jam_rate(t) * 100:4.1f}%")
