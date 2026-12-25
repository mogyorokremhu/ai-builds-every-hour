"""go / movement handler (task 3.5). Importing this module registers it."""
from __future__ import annotations

from .doors import door_of, open_door, passage_block
from .grue import after_move
from .darkness import can_see
from .model import Direction
from .parser import Command
from .verbs import Context, registry
from .verbs_look import describe_room

NO_WAY = "You can't go that way."


def try_move(ctx: Context, direction: Direction) -> str:
    """Move the player through an exit, or explain why not."""
    room = ctx.world.room(ctx.player.location)
    ex = room.exit_toward(direction)
    if ex is None or ex.hidden:
        return NO_WAY
    blocked = ctx.world.blocked.get((room.id, direction))
    if blocked:
        return blocked
    prefix = ""
    door = door_of(ctx.world, room.id, direction)
    if ctx.world.auto_open and door is not None and not door.is_open and not door.locked:
        prefix = "(" + open_door(door).replace("You open", "first opening", 1) + ")\n"
    shut = passage_block(ctx.world, room.id, direction)
    if shut:
        return shut
    was_dark = not can_see(ctx.world, ctx.player)
    ctx.player.move_to(ex.target)
    dest = ctx.world.room(ex.target)
    first_visit = not dest.visited
    dest.visited = True
    text = after_move(ctx, was_dark, prefix + describe_room(ctx, full=first_visit))
    from .combat import arrive  # lazy: combat imports verbs
    extra = arrive(ctx) if "combat" in ctx.world.__dict__ else ""
    return text + "\n" + extra if extra else text


@registry.register("go")
def go(ctx: Context, cmd: Command) -> str:
    """'go north', 'n', 'walk up'. Revisited rooms get the brief description."""
    if not cmd.noun:
        return "Which way do you want to go?"
    if not Direction.is_direction(cmd.noun):
        return f"'{cmd.noun}' isn't a direction you can go."
    return try_move(ctx, Direction.parse(cmd.noun))
