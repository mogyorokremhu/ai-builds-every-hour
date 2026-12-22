"""wait / again / quit / help handlers (task 3.6). Importing registers them."""
from __future__ import annotations

from .parser import Command
from .textwrap_utils import wrap
from .verbs import Context, registry

HELP_TEXT = (
    "Type short commands such as: look, examine <thing>, take <thing>, drop <thing>, "
    "inventory (i), go <direction> or just n/s/e/w/u/d. "
    "Other commands: wait (z), again (g), quit (q), help (?)."
)


@registry.register("wait")
def wait(ctx: Context, cmd: Command) -> str:
    """Let a turn pass without doing anything."""
    ctx.player.moves += 1
    return "Time passes."


@registry.register("again")
def again(ctx: Context, cmd: Command) -> str:
    """Repeat the previous command line."""
    if not ctx.last_line:
        return "There is nothing to repeat yet."
    return registry.run_line(ctx, ctx.last_line)


@registry.register("quit")
def quit_game(ctx: Context, cmd: Command) -> str:
    """Ask the game loop to stop; reports the final score."""
    ctx.quit_requested = True
    return wrap(f"You quit with {ctx.player.score} points in {ctx.player.moves} moves. Goodbye!")


@registry.register("help")
def help_(ctx: Context, cmd: Command) -> str:
    """Print the list of basic commands, plus every registered verb."""
    return wrap(HELP_TEXT) + "\n" + wrap("Known verbs: " + ", ".join(registry.verbs()) + ".")
