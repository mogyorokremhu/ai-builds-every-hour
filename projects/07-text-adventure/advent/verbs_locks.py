"""lock / unlock doors with keys (task 5.3). Importing registers the verbs."""
from __future__ import annotations

from .doors import Door, find_door
from .errors import unknown_noun_message
from .items import Item
from .parser import Command
from .verbs import Context, registry


def _carried(ctx: Context, phrase: str) -> Item | None:
    """A carried item matching `phrase`."""
    phrase = phrase.strip().lower()
    for iid in ctx.player.inventory:
        it = ctx.world.item(iid)
        if phrase == it.name.lower() or phrase in it.aliases or it.matches(phrase):
            return it
    return None


def unlock_door(door: Door, key: Item) -> str:
    """Unlock `door` with `key`; return the message."""
    if door.key_id is None:
        return f"The {door.name} has no lock."
    if not door.locked:
        return f"The {door.name} is already unlocked."
    if key.id != door.key_id:
        return f"The {key.name} doesn't fit the {door.name}."
    door.locked = False
    return f"You unlock the {door.name} with the {key.name}."


def lock_door(door: Door, key: Item) -> str:
    """Lock a closed door with `key`; return the message."""
    if door.key_id is None:
        return f"The {door.name} has no lock."
    if door.locked:
        return f"The {door.name} is already locked."
    if door.is_open:
        return f"You'll have to close the {door.name} first."
    if key.id != door.key_id:
        return f"The {key.name} doesn't fit the {door.name}."
    door.locked = True
    return f"You lock the {door.name} with the {key.name}."


def _run(ctx: Context, cmd: Command, action) -> str:
    door = find_door(ctx.world, ctx.player.location, cmd.noun)
    if door is None:
        return unknown_noun_message(cmd.noun)
    if not cmd.indirect:
        return f"What do you want to {cmd.verb} the {door.name} with?"
    key = _carried(ctx, cmd.indirect)
    if key is None:
        return f"You aren't carrying any {cmd.indirect}."
    return action(door, key)


@registry.register("unlock")
def unlock(ctx: Context, cmd: Command) -> str:
    return _run(ctx, cmd, unlock_door)


@registry.register("lock")
def lock(ctx: Context, cmd: Command) -> str:
    return _run(ctx, cmd, lock_door)


@registry.register("autoopen")
def autoopen(ctx: Context, cmd: Command) -> str:
    """'autoopen on|off' toggles opening closed doors automatically when walking."""
    arg = cmd.noun.strip().lower()
    if arg in ("on", "yes", "true"):
        ctx.world.auto_open = True
    elif arg in ("off", "no", "false"):
        ctx.world.auto_open = False
    elif arg:
        return "Say 'autoopen on' or 'autoopen off'."
    return "Doors will open automatically as you walk." if ctx.world.auto_open \
        else "Doors stay shut until you open them."
