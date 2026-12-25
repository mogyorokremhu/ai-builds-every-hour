"""Game loop class with output buffering (task 3.7).

`Game` wraps a World/Player/Context, feeds input lines through the verb registry and
collects everything printed into a buffer. Front-ends (terminal, browser) call
`submit(line)` and then `flush()` to get the text to show.
"""
from __future__ import annotations

from typing import Callable, Iterable

from .player import Player
from .verbs import Context, registry
from .verbs_look import describe_room
from . import clock, codelocks, daynight, actors, dialogue, dialogue_trees, gifts, darkness, light, secret_exits, senses, verbs_go, verbs_locks, verbs_look, verbs_meta, scoring, switches, crafting, combat, hints, verbs_save, verbs_take, verbs_undo  # noqa: F401  (register verbs)
from .world import World


class Game:
    """Runs turns and buffers output."""

    def __init__(self, world: World, player: Player, intro: str = "") -> None:
        self.ctx = Context(world, player)
        self.intro = intro
        self._buffer: list[str] = []
        self.turns = 0
        self.started = False

    # -- output buffering ------------------------------------------------
    def emit(self, text: str) -> None:
        """Append non-empty text to the output buffer."""
        if text:
            self._buffer.append(text)

    def pending(self) -> int:
        """Number of buffered chunks not yet flushed."""
        return len(self._buffer)

    def flush(self) -> str:
        """Return all buffered output (blank-line separated) and clear the buffer."""
        out = "\n\n".join(self._buffer)
        self._buffer.clear()
        return out

    # -- turn handling -----------------------------------------------------
    @property
    def finished(self) -> bool:
        return self.ctx.quit_requested

    def start(self) -> None:
        """Buffer the intro text and the opening room description (once)."""
        if self.started:
            return
        self.started = True
        self.emit(self.intro)
        self.emit(describe_room(self.ctx, full=True))

    def submit(self, line: str) -> str:
        """Run one input line; the result is buffered and also returned."""
        if self.finished:
            return ""
        line = line.strip()
        if not line:
            reply = "I beg your pardon?"
        else:
            reply = registry.run_line(self.ctx, line)
            self.turns += 1
            from .light import burn_fuel
            from .clock import advance
            advance(self.ctx.world)
            from .idle import tick_actors
            from .react import react_to
            extra = burn_fuel(self.ctx.world, self.ctx.player)
            extra = extra + react_to(self.ctx.world, self.ctx.player.location, line)
            from .events import fire_due
            extra = extra + fire_due(self.ctx.world, self.ctx.player.location)
            from .daemons import fire_daemons
            extra = extra + fire_daemons(self.ctx.world, self.ctx.player.location)
            from .daynight import announce_period_change
            extra = extra + announce_period_change(self.ctx.world, self.ctx.player.location)
            extra = extra + tick_actors(self.ctx.world, self.ctx.player.location)
            if extra:
                reply = reply + "\n" + "\n".join(extra)
        self.emit(reply)
        return reply

    def run_script(self, lines: Iterable[str]) -> str:
        """Feed many lines (stops after quit) and return the flushed transcript."""
        self.start()
        for line in lines:
            if self.finished:
                break
            self.submit(f"{line}")
        return self.flush()

    def play(self, read: Callable[[str], str] = input, write: Callable[[str], None] = print) -> None:
        """Interactive loop using injectable read/write functions."""
        self.start()
        write(self.flush())
        while not self.finished:
            try:
                line = read("> ")
            except EOFError:
                break
            self.submit(line)
            write(self.flush())
