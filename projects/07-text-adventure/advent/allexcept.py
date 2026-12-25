"""'take all except lamp' / 'drop everything but key and coin' (task 13.4).

The parser leaves the whole phrase in `cmd.noun`. `parse_all` splits it into the 'all' word
and the excluded noun phrases; `select` filters a candidate item list against them.
"""
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from .items import Item
    from .verbs import Context

ALL_WORDS = ("all", "everything")
EXCEPT_WORDS = ("except", "but", "besides", "excluding", "apart from")
_SPLIT = re.compile(r"\s*(?:,|\band\b)\s*")


def parse_all(noun: str) -> list[str] | None:
    """None if `noun` isn't an 'all' phrase; else the list of excluded phrases (maybe empty)."""
    text = noun.strip().lower()
    for word in ALL_WORDS:
        if text == word:
            return []
        if text.startswith(word + " "):
            rest = text[len(word):].strip()
            for ex in sorted(EXCEPT_WORDS, key=len, reverse=True):
                if rest == ex or rest.startswith(ex + " "):
                    tail = rest[len(ex):].strip()
                    return [p for p in _SPLIT.split(tail) if p.strip()]
    return None


def _matches(item: "Item", phrase: str) -> bool:
    phrase = phrase.strip()
    if phrase.startswith("the "):
        phrase = phrase[4:]
    name = item.name.lower()
    words = set(name.split())
    return (phrase == name or phrase in item.aliases or item.matches(phrase)
            or (bool(phrase) and all(w in words for w in phrase.split())))


def select(items: list["Item"], excluded: list[str]) -> tuple[list["Item"], list[str]]:
    """Return (kept items, phrases that matched nothing in `items`)."""
    kept = list(items)
    unknown = []
    for phrase in excluded:
        hit = [i for i in kept if _matches(i, phrase)]
        if not hit:  # commas are stripped by the tokenizer: 'key coin pen' is a run of names
            pw = set(phrase.split())
            hit = [i for i in kept if i.name.lower().split()[-1] in pw
                   or any(a in pw for a in i.aliases)]
        if not hit:
            unknown.append(phrase)
        kept = [i for i in kept if i not in hit]
    return kept, unknown


def unknown_note(unknown: list[str]) -> str:
    if not unknown:
        return ""
    return "(Ignoring: " + ", ".join(unknown) + " - not here.)\n"
