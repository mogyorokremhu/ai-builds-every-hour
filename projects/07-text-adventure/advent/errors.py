"""Player-facing error messages for unknown verbs/nouns and incomplete commands."""
from __future__ import annotations

from typing import Iterable

from .parser import Command
from .synonyms import is_known_verb

# Verbs that make no sense without an object.
NEEDS_NOUN: frozenset[str] = frozenset(
    {"take", "drop", "examine", "open", "close", "put", "wear", "remove", "lock", "unlock",
     "give", "ask", "talk", "go"}
)
# Verbs that also need an indirect object ("put X in ___").
NEEDS_INDIRECT: dict[str, str] = {"put": "where", "lock": "with what", "unlock": "with what"}

_UNKNOWN_VERB = (
    "I don't know the word \"{v}\".",
    "\"{v}\" isn't something I understand.",
    "Sorry, \"{v}\" is beyond me.",
)


def unknown_verb_message(verb: str, variant: int = 0) -> str:
    """Message for a verb the game doesn't know; `variant` picks a phrasing deterministically."""
    return _UNKNOWN_VERB[variant % len(_UNKNOWN_VERB)].format(v=verb)


def unknown_noun_message(noun: str) -> str:
    """Message for a noun that isn't here ('You can't see any lamp here.')."""
    return f"You can't see any {noun} here."


def missing_noun_message(verb: str) -> str:
    """Message when a verb needs an object ('What do you want to take?')."""
    if verb == "go":
        return "Which way do you want to go?"
    if verb == "talk":
        return "Who do you want to talk to?"
    if verb == "ask":
        return "Who do you want to ask?"
    return f"What do you want to {verb}?"


def missing_indirect_message(cmd: Command) -> str:
    """Message for 'put key' with no destination."""
    how = NEEDS_INDIRECT.get(cmd.verb, "where")
    return f"{cmd.verb.capitalize()} {cmd.noun} {how}?"


def check_command(cmd: Command, visible_nouns: Iterable[str] | None = None) -> str | None:
    """Return an error message for `cmd`, or None if it looks well-formed.

    `cmd.verb` should already be canonical (see shortcuts.parse_normalized). If
    `visible_nouns` is given, the noun must match one of them (case-insensitive,
    whole phrase or last word, so 'key' matches 'brass key'); directions after
    'go' are exempt.
    """
    if not is_known_verb(cmd.verb):
        return unknown_verb_message(cmd.verb)
    if cmd.verb in NEEDS_NOUN and not cmd.noun:
        return missing_noun_message(cmd.verb)
    if cmd.verb in NEEDS_INDIRECT and cmd.noun and cmd.prep and not cmd.indirect:
        return missing_indirect_message(cmd)
    if visible_nouns is not None and cmd.noun and cmd.verb not in ("go", "talk", "ask", "give"):
        names = [n.lower() for n in visible_nouns]
        target = cmd.noun.lower()
        if not any(target == n or target == n.split()[-1] or n.endswith(" " + target) for n in names):
            return unknown_noun_message(cmd.noun)
    return None
