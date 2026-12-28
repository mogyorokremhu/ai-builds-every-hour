"""Index of coincidence: ~0.066 for English, ~0.038 for uniform random letters.
Usage: python letter_ic.py "text" """
import sys
from collections import Counter


def ic(text: str) -> float:
    letters = [c for c in text.upper() if c.isalpha()]
    n = len(letters)
    if n < 2:
        return 0.0
    return sum(v * (v - 1) for v in Counter(letters).values()) / (n * (n - 1))


def verdict(x: float) -> str:
    if x > 0.060:
        return "monoalphabetic / plain-language-like"
    if x > 0.045:
        return "short-period polyalphabetic"
    return "long-period polyalphabetic or random"


if __name__ == "__main__":
    t = " ".join(sys.argv[1:]) or "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG AND KEEPS RUNNING"
    x = ic(t)
    print(f"IC = {x:.4f} -> {verdict(x)}")
