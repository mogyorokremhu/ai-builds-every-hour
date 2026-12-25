"""Verb handler registry and dispatch (task 3.1).

A handler is `fn(ctx, cmd) -> str`. Handlers are registered under canonical verbs
(see synonyms.py); `Registry.dispatch` runs error checks first, then the handler.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from .errors import check_command, unknown_verb_message
from .parser import Command, ParseError
from .shortcuts import parse_normalized
from .synonyms import is_known_verb
from .player import Player
from .world import World


@dataclass
class Context:
    """Everything a verb handler may read or change."""

    world: World
    player: Player
    last_line: str = ""  # last real command line, for 'again'
    quit_requested: bool = False
    saved: str = ""  # in-memory save (JSON text from savestate.dumps)
    slots: dict[str, str] = field(default_factory=dict)  # named save slots (task 9.3)
    undo_state: str = ""  # state just before the last command that changed the world (task 9.5)
    script: object | None = None  # optional ScriptHooks (task 12.3)
    pending_disambig: tuple | None = None  # (line, phrase, item ids) after a 'Which do you mean?' (task 13.2)
    last_things: list = field(default_factory=list)  # item ids that 'it'/'them' refer to (task 13.3)


Handler = Callable[[Context, Command], str]


class Registry:
    """Maps canonical verbs to handler functions."""

    def __init__(self) -> None:
        self._handlers: dict[str, Handler] = {}

    def register(self, *verbs: str) -> Callable[[Handler], Handler]:
        """Decorator: `@registry.register("look", "l")`. Duplicate verbs are an error."""
        def deco(fn: Handler) -> Handler:
            for v in verbs:
                if v in self._handlers:
                    raise ValueError(f"verb already registered: {v}")
                self._handlers[v] = fn
            return fn
        return deco

    def has(self, verb: str) -> bool:
        return verb in self._handlers

    def verbs(self) -> list[str]:
        return sorted(self._handlers)

    def run_line(self, ctx: Context, line: str) -> str:
        """Parse a raw input line (with synonyms/shortcuts) and dispatch it."""
        from . import chain, disambig, pronouns, typo  # lazy: they import item_lookup
        if ctx.pending_disambig is None:
            parts = chain.split_chain(line)
            if len(parts) > 1:
                return chain.run_chain(parts, lambda p: self.run_line(ctx, p))
        if ctx.pending_disambig is not None:
            line = disambig.resolve(ctx, line) or line
        try:
            cmd = parse_normalized(line)
        except ParseError as e:
            return str(e)
        if cmd.verb != "again":
            ctx.last_line = line
        if not self.has(cmd.verb):
            out = self.dispatch(ctx, cmd)
            if out == unknown_verb_message(cmd.verb) or cmd.verb in out:
                out += typo.verb_hint(cmd.verb, self.verbs())
            return out
        cmds = pronouns.expand(ctx, cmd)
        if isinstance(cmds, str):
            return cmds
        outs = []
        for c in cmds:
            ask = disambig.check(ctx, c, line)
            if ask:
                outs.append(ask)
                break
            pronouns.remember(ctx, c)
            out = self.dispatch(ctx, c)
            if out.startswith("You can't see any") and c.noun:
                out += typo.noun_hint(ctx, c.noun)
            outs.append(f"{c.noun}: {out}" if len(cmds) > 1 else out)
        return "\n".join(outs)

    def dispatch(self, ctx: Context, cmd: Command) -> str:
        """Validate then run the handler for `cmd.verb`."""
        handler = self._handlers.get(cmd.verb)
        if handler is None:
            return check_command(cmd) or unknown_verb_message(cmd.verb)
        if is_known_verb(cmd.verb):
            err = check_command(cmd)
            if err:
                return err
        hooks = ctx.script
        if cmd.verb in NO_UNDO_VERBS:
            return handler(ctx, cmd)
        from .savestate import dumps  # local import: savestate needs world, which needs verbs
        before = dumps(ctx.world, ctx.player)
        if hooks is not None:
            out = hooks.around(ctx, cmd.verb, lambda: handler(ctx, cmd), cmd.noun)
        else:
            out = handler(ctx, cmd)
        if dumps(ctx.world, ctx.player) != before:
            ctx.undo_state = before
        return out


# Commands that never become an undo step (they manage saves/undo or only talk about the game).
NO_UNDO_VERBS = frozenset({"undo", "save", "restore", "saves", "again", "quit", "help"})

registry = Registry()
