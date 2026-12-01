"""Wordle feedback scoring and a simple candidate-filtering solver."""
from __future__ import annotations
from collections import Counter

WORDS = """crane slate trace stare arise raise adieu audio about other house mouse plate
flake brake drake shake snake stake stale steal least tales crate grate irate crane
brick prick trick click flick quick quirk smart start apart party carry marry""".split()


def score(guess: str, answer: str) -> str:
    """Return feedback string: g=green, y=yellow, x=gray (handles repeated letters)."""
    res = ["x"] * len(guess)
    left = Counter()
    for i, (g, a) in enumerate(zip(guess, answer)):
        if g == a:
            res[i] = "g"
        else:
            left[a] += 1
    for i, g in enumerate(guess):
        if res[i] == "x" and left[g] > 0:
            res[i] = "y"
            left[g] -= 1
    return "".join(res)


def solve(answer: str, words: list[str], first: str = "crane") -> list[str]:
    cands = sorted(set(words))
    guesses = []
    guess = first
    while True:
        guesses.append(guess)
        fb = score(guess, answer)
        if fb == "g" * len(answer):
            return guesses
        cands = [w for w in cands if score(guess, w) == fb]
        guess = cands[0]


def main() -> None:
    assert score("crane", "crane") == "ggggg"
    assert score("speed", "abide") == "xxyxy"
    assert score("allee", "apple") == "gyxxg"
    for target in ["stale", "quick", "party", "house"]:
        path = solve(target, WORDS)
        print(target, "->", " ".join(path))
        assert path[-1] == target and len(path) <= 6
    print("ok")


if __name__ == "__main__":
    main()
