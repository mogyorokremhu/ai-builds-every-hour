"""Hook script rules into the verbs (task 12.3).

``ScriptHooks`` owns a parsed rule set and an interpreter. ``Registry.dispatch`` calls
``around(ctx, run)`` which snapshots the inventory and location, runs the verb, and then fires
events from what changed: ``take``/``drop`` per item (noun = item id), ``exit``/``enter`` per room
(noun = room id) and ``look`` when the player looked at the room. Output from rules is appended to
the verb's reply; ``win``/``lose`` end the game.
"""
from __future__ import annotations

import random as _random
from typing import Callable

from .scripthost import GameHost
from .scriptrules import Rule, parse_script, rules_for
from .scriptvm import Interpreter, VarStore


class ScriptHooks:
    def __init__(self, ctx, source: str = "", rng: _random.Random | None = None) -> None:
        self.rules: tuple[Rule, ...] = parse_script(source) if source else ()
        self.store = VarStore()
        self.interp = Interpreter(self.store, GameHost(ctx.world, ctx.player, rng))
        self.fired: list[tuple[str, str | None]] = []

    def fire(self, ctx, event: str, noun: str | None = None) -> list[str]:
        """Run every rule matching the event; returns the text they said."""
        lines: list[str] = []
        for rule in rules_for(self.rules, event, noun):
            self.fired.append((event, noun))
            out = self.interp.run(rule.body)
            lines.extend(out.output)
            if out.ended:
                lines.append("*** You have won ***" if out.ended == "win" else "*** You have lost ***")
                ctx.quit_requested = True
                break
        return lines

    def around(self, ctx, verb: str, run: Callable[[], str]) -> str:
        """Run a verb handler and fire the events it caused."""
        if not self.rules:
            return run()
        inv, loc = list(ctx.player.inventory), ctx.player.location
        reply = run()
        events: list[tuple[str, str | None]] = []
        events += [("take", i) for i in ctx.player.inventory if i not in inv]
        events += [("drop", i) for i in inv if i not in ctx.player.inventory]
        if ctx.player.location != loc:
            events += [("exit", loc), ("enter", ctx.player.location)]
        if verb in ("look", "l") and ctx.player.location == loc:
            events.append(("look", loc))
        extra: list[str] = []
        for ev, noun in events:
            extra += self.fire(ctx, ev, noun)
            if ctx.quit_requested:
                break
        return reply + ("\n" + "\n".join(extra) if extra else "")
