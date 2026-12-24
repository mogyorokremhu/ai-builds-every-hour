"""Verb synonym table: map the many ways players phrase an action to one canonical verb."""
from __future__ import annotations

_GROUPS: dict[str, tuple[str, ...]] = {
    "take": ("get", "grab", "pick", "carry", "hold", "snatch", "collect"),
    "drop": ("discard", "release", "toss", "throw", "dump"),
    "look": ("l", "peek", "gaze", "stare", "see"),
    "examine": ("x", "inspect", "check", "study", "read", "describe"),
    "inventory": ("i", "inv", "items", "possessions"),
    "go": ("walk", "run", "move", "travel", "head", "enter"),
    "open": ("unwrap",),
    "close": ("shut",),
    "put": ("place", "set", "insert", "stash"),
    "wait": ("z", "rest", "sleep"),
    "again": ("g", "repeat"),
    "quit": ("q", "exit", "bye"),
    "help": ("h", "?", "hint", "commands"),
    "talk": ("speak", "chat", "converse"),
    "ask": ("query", "question"),
    "give": ("offer", "hand", "donate"),
    "wear": ("don",),
    "remove": ("doff",),
    "listen": ("hear",),
    "smell": ("sniff",),
    "touch": ("feel", "pat", "rub"),
    "save": ("store",),
    "restore": ("load", "resume"),
    "lock": ("bolt",),
    "unlock": ("unbolt",),
}

SYNONYMS: dict[str, str] = {alias: canon for canon, aliases in _GROUPS.items() for alias in aliases}
CANONICAL: frozenset[str] = frozenset(_GROUPS)


def canonical_verb(word: str) -> str:
    """Return the canonical verb for `word` (unchanged if it has no known synonym)."""
    w = word.strip().lower()
    return SYNONYMS.get(w, w)


def is_known_verb(word: str) -> bool:
    """True if `word` is a canonical verb or a registered synonym."""
    w = word.strip().lower()
    return w in CANONICAL or w in SYNONYMS


def synonyms_of(verb: str) -> tuple[str, ...]:
    """All aliases registered for a canonical verb (empty tuple if none)."""
    return _GROUPS.get(canonical_verb(verb), ())
