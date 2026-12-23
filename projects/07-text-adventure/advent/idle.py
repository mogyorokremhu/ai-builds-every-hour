"""NPC idle movement along routes (task 7.5).

`set_route(world, actor_id, rooms, mode="loop", every=1)` makes an actor walk a list of room ids, one step
every `every` turns. Modes: `loop` (wrap around) or `pingpong` (walk there and back). `tick_actors(world,
player_room)` advances every routed actor by one turn and returns the lines the player sees: "Mara
arrives." / "Mara leaves." Actors are paused with `pause_route` (e.g. while talking) and resumed with `resume_route`.
"""
from __future__ import annotations

from .actors import actor_location, get_actor, move_actor
from .world import World


def _routes(world: World) -> dict[str, dict]:
    return world.__dict__.setdefault("actor_routes", {})


def set_route(world: World, actor_id: str, rooms: list[str], mode: str = "loop", every: int = 1) -> None:
    """Give an actor a walking route. The actor is placed at the first room."""
    get_actor(world, actor_id)
    if len(rooms) < 2:
        raise ValueError("a route needs at least two rooms")
    if mode not in ("loop", "pingpong"):
        raise ValueError(f"unknown route mode: {mode}")
    if every < 1:
        raise ValueError("every must be >= 1")
    for r in rooms:
        world.room(r)
    move_actor(world, actor_id, rooms[0])
    _routes(world)[actor_id] = {"rooms": list(rooms), "mode": mode, "every": every,
                                "index": 0, "dir": 1, "wait": every, "paused": False}


def clear_route(world: World, actor_id: str) -> None:
    _routes(world).pop(actor_id, None)


def pause_route(world: World, actor_id: str) -> None:
    if actor_id in _routes(world):
        _routes(world)[actor_id]["paused"] = True


def resume_route(world: World, actor_id: str) -> None:
    if actor_id in _routes(world):
        _routes(world)[actor_id]["paused"] = False


def next_index(index: int, direction: int, size: int, mode: str) -> tuple[int, int]:
    """Return the (index, direction) after one step along a route."""
    if mode == "loop":
        return (index + 1) % size, 1
    new = index + direction
    if new >= size or new < 0:
        direction = -direction
        new = index + direction
    return new, direction


def tick_actors(world: World, player_room: str) -> list[str]:
    """Advance all routed actors one turn; describe arrivals and departures near the player."""
    lines: list[str] = []
    for actor_id, route in _routes(world).items():
        if route["paused"]:
            continue
        route["wait"] -= 1
        if route["wait"] > 0:
            continue
        route["wait"] = route["every"]
        before = actor_location(world, actor_id)
        route["index"], route["dir"] = next_index(route["index"], route["dir"], len(route["rooms"]), route["mode"])
        after = route["rooms"][route["index"]]
        if after == before:
            continue
        move_actor(world, actor_id, after)
        name = get_actor(world, actor_id).name
        if before == player_room:
            lines.append(f"{name} leaves.")
        elif after == player_room:
            lines.append(f"{name} arrives.")
    return lines
