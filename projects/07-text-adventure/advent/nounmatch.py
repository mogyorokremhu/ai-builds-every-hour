"""Multi-word noun matching: 'old brass key' / 'brass key' / 'key' against item names."""
from __future__ import annotations

from .items import Item


def words(text: str) -> list[str]:
    """Lower-cased words of a phrase."""
    return text.lower().split()


def match_score(item: Item, phrase: str) -> int:
    """How well `phrase` names `item`: 0 = no match, higher = better.

    4 exact name/alias, 3 phrase is a trailing part of the name ('brass key'),
    2 every phrase word occurs in the name or one alias in any order ('key brass'),
    1 only the head noun (last word of the name) matches.
    """
    pw = words(phrase)
    if not pw:
        return 0
    name = words(item.name)
    if pw == name or " ".join(pw) in item.aliases:
        return 4
    if len(pw) <= len(name) and name[-len(pw):] == pw:
        return 3
    for pool in [name] + [words(a) for a in item.aliases]:
        if set(pw) <= set(pool):
            return 2
    if len(pw) == 1 and pw[0] == name[-1]:
        return 1
    return 0


def rank_matches(items: list[Item], phrase: str) -> list[Item]:
    """Matching items, best score first; ties keep their original order."""
    scored = [(match_score(it, phrase), i, it) for i, it in enumerate(items)]
    scored = [s for s in scored if s[0] > 0]
    scored.sort(key=lambda s: (-s[0], s[1]))
    return [it for _, _, it in scored]


def best_matches(items: list[Item], phrase: str) -> list[Item]:
    """All items tied for the best score (more than one means the phrase is ambiguous)."""
    ranked = rank_matches(items, phrase)
    if not ranked:
        return []
    top = match_score(ranked[0], phrase)
    return [it for it in ranked if match_score(it, phrase) == top]


def mismatched_adjective(items: list[Item], phrase: str) -> str:
    """For 'red key' when only a 'brass key' exists, return 'red' (else '')."""
    pw = words(phrase)
    if len(pw) < 2:
        return ""
    for it in items:
        if pw[-1] == words(it.name)[-1]:
            known = set(words(it.name))
            for w in pw[:-1]:
                if w not in known:
                    return w
    return ""
