"""Burstiness: do occurrences of a word cluster together or spread out evenly?"""
import re
import statistics


def positions(text: str, word: str) -> list[int]:
    words = re.findall(r"[a-z']+", text.lower())
    return [i for i, w in enumerate(words) if w == word.lower()]


def burstiness(text: str, word: str) -> float | None:
    """B = (sigma - mu) / (sigma + mu) of gaps between hits: -1 regular, 0 random, +1 bursty."""
    pos = positions(text, word)
    if len(pos) < 3:
        return None
    gaps = [b - a for a, b in zip(pos, pos[1:])]
    mu, sigma = statistics.mean(gaps), statistics.pstdev(gaps)
    return (sigma - mu) / (sigma + mu)


if __name__ == "__main__":
    regular = " ".join(["x a a a"] * 6)
    bursty = "x x x x x " + "a " * 40 + "x x x x x"
    br, bb = burstiness(regular, "x"), burstiness(bursty, "x")
    print(f"regular B = {br:.2f}\nbursty  B = {bb:.2f}")
    assert br == -1.0 and bb > 0.3
    assert burstiness("x y", "x") is None
    print("ok")
