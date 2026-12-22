"""Direction shortcuts: 'n', 'go north', 'walk up' all become go <direction>."""
from __future__ import annotations

from dataclasses import replace

from .model import Direction
from .parser import Command, parse
from .synonyms import canonical_verb


def expand_shortcuts(cmd: Command) -> Command:
    """Rewrite bare directions and 'go/walk/run <dir>' into Command('go', '<full dir name>').

    Commands that don't involve a direction are returned untouched.
    """
    if not cmd.noun and not cmd.prep and Direction.is_direction(cmd.verb):
        return replace(cmd, verb="go", noun=Direction.parse(cmd.verb).value)
    if canonical_verb(cmd.verb) == "go" and cmd.noun:
        words = cmd.noun.split()
        if len(words) == 1 and Direction.is_direction(words[0]):
            return replace(cmd, verb="go", noun=Direction.parse(words[0]).value)
    return cmd


def parse_normalized(line: str) -> Command:
    """parse() + synonym canonicalisation + direction shortcuts, in one call."""
    cmd = parse(line)
    cmd = replace(cmd, verb=canonical_verb(cmd.verb))
    return expand_shortcuts(cmd)
