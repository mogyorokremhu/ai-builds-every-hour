"""Disambiguation questions: 'take key' with two keys here asks 'Which do you mean...?'.

The question is remembered on `ctx.pending_disambig`; if the next input names one of the
candidates ('brass', 'the iron one', 'second') the original command is re-run with the
full item name filled in. Any other input simply cancels the question.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from .item_lookup import visible_items
from .nounmatch import best_matches, words
from .parser import Command

if TYPE_CHECKING:  # pragma: no cover
    from .verbs import Context

ORDINALS = {"first": 0, "1st": 0, "second": 1, "2nd": 1, "third": 2, "3rd": 2, "last": -1}
SKIP_WORDS = {"all", "everything"}
FILLER = {"the", "a", "an", "one", "that", "this", "i", "mean"}


def ambiguous_items(ctx: "Context", phrase: str) -> list:
    """Visible items tied for best match of `phrase` (empty unless there are 2 or more)."""
    phrase = phrase.strip().lower()
    if not phrase or phrase in SKIP_WORDS:
        return []
    unique = {i.id: i for i in visible_items(ctx)}  # an item can be listed twice
    found = best_matches(list(unique.values()), phrase)
    if len({i.name.lower() for i in found}) < 2:  # identical names cannot be told apart
        return []
    return found


def question(items: list) -> str:
    """'Which do you mean, the iron key or the old brass key?'"""
    names = [f"the {i.name}" for i in items]
    if len(names) == 2:
        listed = " or ".join(names)
    else:
        listed = ", ".join(names[:-1]) + ", or " + names[-1]
    return f"Which do you mean, {listed}?"


def check(ctx: "Context", cmd: Command, line: str) -> str:
    """If the command's noun (or indirect) is ambiguous, remember it and return the question."""
    for phrase in (cmd.noun, cmd.indirect):
        items = ambiguous_items(ctx, phrase)
        if items:
            ctx.pending_disambig = (line, phrase.strip().lower(), [i.id for i in items])
            return question(items)
    return ""


def choose(ctx: "Context", reply: str):
    """Pick one pending candidate from `reply`, or None if it names none (or several)."""
    _, _, ids = ctx.pending_disambig
    cands = [ctx.world.item(i) for i in ids]
    ws = [w for w in words(reply) if w not in FILLER]
    if len(ws) == 1 and ws[0] in ORDINALS:
        idx = ORDINALS[ws[0]]
        try:
            return cands[idx]
        except IndexError:
            return None
    if not ws:
        return None
    hits = best_matches(cands, " ".join(ws))
    return hits[0] if len(hits) == 1 else None


def resolve(ctx: "Context", reply: str) -> str:
    """Answer a pending question: return the rewritten original line, or '' to carry on as normal.

    The pending question is always cleared.
    """
    if ctx.pending_disambig is None:
        return ""
    line, phrase, _ = ctx.pending_disambig
    item = choose(ctx, reply)
    ctx.pending_disambig = None
    if item is None:
        return ""
    low = line.lower()
    pos = low.rfind(phrase)
    if pos < 0:
        return ""
    return line[:pos] + item.name + line[pos + len(phrase):]
