"""Kasiski examination: guess a Vigenere key length from distances between repeated trigrams.
Usage: python kasiski.py "ciphertext"  -> candidate key lengths ranked by how many distances they divide."""
import sys
from collections import Counter


def repeat_distances(text: str, n: int = 3) -> list[int]:
    s = "".join(c for c in text.upper() if c.isalpha())
    seen: dict[str, int] = {}
    out: list[int] = []
    for i in range(len(s) - n + 1):
        g = s[i:i + n]
        if g in seen:
            out.append(i - seen[g])
        seen[g] = i
    return out


def key_length_votes(text: str, max_len: int = 16) -> list[tuple[int, int]]:
    votes: Counter[int] = Counter()
    for d in repeat_distances(text):
        for k in range(2, max_len + 1):
            if d % k == 0:
                votes[k] += 1
    return sorted(votes.items(), key=lambda kv: (-kv[1], kv[0]))


if __name__ == "__main__":
    ct = sys.argv[1] if len(sys.argv) > 1 else "LXFOPVEFRNHRLXFOPVEFRNHR"
    for k, v in key_length_votes(ct)[:5]:
        print(f"length {k}: {v} votes")
