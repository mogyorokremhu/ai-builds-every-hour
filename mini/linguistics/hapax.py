"""Hapax legomena and type-token ratio: vocabulary richness of a text."""
import re
from collections import Counter


def words(text: str) -> list[str]:
    return re.findall(r"[a-z']+", text.lower())


def hapaxes(tokens: list[str]) -> list[str]:
    """Words that occur exactly once, in order of first appearance."""
    c = Counter(tokens)
    seen, out = set(), []
    for t in tokens:
        if c[t] == 1 and t not in seen:
            seen.add(t)
            out.append(t)
    return out


def type_token_ratio(tokens: list[str]) -> float:
    return len(set(tokens)) / len(tokens) if tokens else 0.0


def root_ttr(tokens: list[str]) -> float:
    """Guiraud's index: types / sqrt(tokens), less sensitive to text length than plain TTR."""
    return len(set(tokens)) / len(tokens) ** 0.5 if tokens else 0.0


if __name__ == "__main__":
    t = words("the cat saw the dog and the dog saw a bird")
    print(hapaxes(t), round(type_token_ratio(t), 3), round(root_ttr(t), 3))
    assert hapaxes(t) == ["cat", "and", "a", "bird"]
    assert type_token_ratio(["a", "a", "a", "a"]) == 0.25
    assert type_token_ratio([]) == 0.0
    print("ok")
