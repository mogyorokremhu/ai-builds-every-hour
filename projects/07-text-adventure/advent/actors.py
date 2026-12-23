"""Actors (task 7.1): non-player characters that stand in rooms.

An `Actor` has an id, name, description and aliases like an item, but it is never carried. Placement is stored
on the world (`world.actor_location`). `describe_room` lists actors present ("Mara is here."), and `look at
<actor>` / `examine` shows the actor's description. Importing registers the `people` verb.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .parser import Command
from .textwrap_utils import sentence_list
from .verbs import Context, registry
from .world import World


@dataclass
class Actor:
    """A character in the world."""

    id: str
    name: str
    description: str
    aliases: tuple[str, ...] = field(default_factory=tuple)
    greeting: str = ""

    def __post_init__(self) -> None:
        self.aliases = tuple(a.lower() for a in self.aliases)

    def matches(self, word: str) -> bool:
        w = word.strip().lower()
        n = self.name.lower()
        return bool(w) and (w == n or w in self.aliases or w == n.split()[-1] or w == n.split()[0])


def _actors(world: World) -> dict[str, Actor]:
    return world.__dict__.setdefault("actors", {})


def _where(world: World) -> dict[str, str | None]:
    return world.__dict__.setdefault("actor_location", {})


def add_actor(world: World, actor: Actor, room_id: str | None) -> Actor:
    """Register an actor and place it in a room (None = off stage)."""
    if actor.id in _actors(world):
        raise ValueError(f"duplicate actor id: {actor.id}")
    if room_id is not None:
        world.room(room_id)
    _actors(world)[actor.id] = actor
    _where(world)[actor.id] = room_id
    return actor


def get_actor(world: World, actor_id: str) -> Actor:
    try:
        return _actors(world)[actor_id]
    except KeyError:
        raise KeyError(f"unknown actor: {actor_id}") from None


def actor_location(world: World, actor_id: str) -> str | None:
    get_actor(world, actor_id)
    return _where(world)[actor_id]


def move_actor(world: World, actor_id: str, room_id: str | None) -> None:
    get_actor(world, actor_id)
    if room_id is not None:
        world.room(room_id)
    _where(world)[actor_id] = room_id


def actors_in(world: World, room_id: str) -> list[Actor]:
    """Actors standing in a room, in registration order."""
    return [_actors(world)[a] for a, loc in _where(world).items() if loc == room_id]


def find_actor_in(world: World, room_id: str, word: str | None) -> Actor | None:
    if not word:
        return None
    for a in actors_in(world, room_id):
        if a.matches(word):
            return a
    return None


def presence_line(world: World, room_id: str) -> str:
    """'Mara is here.' / 'Mara and Tom are here.' or '' when nobody is."""
    names = [a.name for a in actors_in(world, room_id)]
    if not names:
        return ""
    return f"{sentence_list(names)} {'is' if len(names) == 1 else 'are'} here."


@registry.register("people", "who")
def people(ctx: Context, cmd: Command) -> str:
    line = presence_line(ctx.world, ctx.player.location)
    return line or "There is no one else here."
