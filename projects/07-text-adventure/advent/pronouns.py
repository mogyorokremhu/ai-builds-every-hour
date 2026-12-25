"""Pronouns: 'take lamp' then 'light it' / 'drop them'.

The items named by the last command that mentioned something visible are remembered on
`ctx.last_things` (item ids). 'it' and 'them' in a later command's noun or indirect slot
are replaced by those items' names. With several remembered items, 'them' runs the
command once per item.
"""
from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from .item_lookup import find_visible
from .parser import Command

if TYPE_CHECKING:  # pragma: no cover
    from .verbs import Context

PRONOUNS = {"it", "them", "him", "her", "that", "those", "these", "this"}
PLURAL = {"them", "those", "these"}


def uses_pronoun(cmd: Command) -> bool:
    """True if the noun or indirect slot is a bare pronoun."""
    return cmd.noun.strip().lower() in PRONOUNS or cmd.indirect.strip().lower() in PRONOUNS


def no_referent(word: str) -> str:
    return f"I'm not sure what '{word}' refers to."


def expand(ctx: "Context", cmd: Command) -> list[Command] | str:
    """Replace pronouns in `cmd`. Returns commands to run, or an error message string."""
    if not uses_pronoun(cmd):
        return [cmd]
    names = [ctx.world.item(i).name for i in ctx.last_things if i in ctx.world.items]
    slots = [s for s in ("noun", "indirect") if getattr(cmd, s).strip().lower() in PRONOUNS]
    for slot in slots:
        word = getattr(cmd, slot).strip().lower()
        if not names:
            return no_referent(word)
    first = getattr(cmd, slots[0]).strip().lower()
    if len(slots) == 1 and first in PLURAL and len(names) > 1:
        return [replace(cmd, **{slots[0]: n}) for n in names]
    if len(slots) == 2 and len(names) < 2:
        return no_referent(first)  # 'put it in it' makes no sense
    if len(slots) == 2:
        return [replace(cmd, noun=names[0], indirect=names[1])]
    return [replace(cmd, **{slots[0]: names[0]})]


def remember(ctx: "Context", cmd: Command) -> None:
    """Remember the item `cmd` talked about (its noun, else its indirect object)."""
    for phrase in (cmd.noun, cmd.indirect):
        if phrase.strip().lower() in PRONOUNS:
            return  # keep the old referent
        item = find_visible(ctx, phrase) if phrase.strip() else None
        if item is not None:
            ctx.last_things = [item.id]
            return
