"""Jaccard and Dice similarity of two strings via character bigrams."""
import sys


def bigrams(s: str) -> set[str]:
    s = s.lower()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def jaccard(a: str, b: str) -> float:
    x, y = bigrams(a), bigrams(b)
    return len(x & y) / len(x | y) if x | y else 1.0


def dice(a: str, b: str) -> float:
    x, y = bigrams(a), bigrams(b)
    return 2 * len(x & y) / (len(x) + len(y)) if x or y else 1.0


if __name__ == "__main__":
    a, b = (sys.argv[1:3] + ["night", "nacht"])[:2] if len(sys.argv) < 3 else sys.argv[1:3]
    print(f"jaccard={jaccard(a, b):.3f} dice={dice(a, b):.3f}")
