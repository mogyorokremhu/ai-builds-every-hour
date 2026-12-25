"""Typo suggestions: 'tkae lamp' -> "I don't know 'tkae'. Did you mean 'take'?" (task 13.6).

`suggest_verb` finds the closest known verb or synonym; `suggest_noun` the closest visible item
name or alias. Both use difflib with a cutoff and an extra transposition check, so a swapped
pair of letters is always caught even in short words.
"""
from __future__ import annotations

import difflib
from typing import Iterable, TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from .verbs import Context

CUTOFF = 0.75


def _transposed(a: str, b: str) -> bool:
    """True if `a` equals `b` with exactly one adjacent pair of letters swapped."""
    if len(a) != len(b) or a == b:
        return False
    diff = [i for i in range(len(a)) if a[i] != b[i]]
    return len(diff) == 2 and diff[1] == diff[0] + 1 and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]]


def closest(word: str, candidates: Iterable[str]) -> str | None:
    """Best candidate for a misspelt `word`, or None when nothing is close."""
    w = word.strip().lower()
    if len(w) < 3:
        return None
    pool = sorted({c.lower() for c in candidates if c})
    for c in pool:
        if _transposed(w, c):
            return c
    hits = difflib.get_close_matches(w, pool, n=1, cutoff=CUTOFF)
    return hits[0] if hits else None


def suggest_verb(word: str, known: Iterable[str]) -> str | None:
    """Closest known verb (canonical or synonym) to `word`."""
    from .synonyms import SYNONYMS

    return closest(word, [*known, *SYNONYMS])


def suggest_noun(ctx: "Context", phrase: str) -> str | None:
    """Closest name/alias of an item the player can see."""
    from .item_lookup import visible_items

    names: list[str] = []
    for it in visible_items(ctx):
        names.append(it.name)
        names.extend(it.aliases)
        names.extend(it.name.lower().split())
    return closest(phrase, names)


def verb_hint(word: str, known: Iterable[str]) -> str:
    """' Did you mean 'x'?' suffix for an unknown verb, or '' if nothing is close."""
    s = suggest_verb(word, known)
    return f" Did you mean '{s}'?" if s else ""


def noun_hint(ctx: "Context", phrase: str) -> str:
    """' Did you mean 'x'?' suffix for an unseen noun, or '' if nothing is close."""
    s = suggest_noun(ctx, phrase)
    return f" Did you mean '{s}'?" if s else ""
