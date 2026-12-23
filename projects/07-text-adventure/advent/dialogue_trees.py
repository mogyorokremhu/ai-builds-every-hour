"""Dialogue trees (task 7.3): branching conversations with numbered choices.

A tree is a dict of nodes. `add_tree(world, actor_id, nodes, root="start")` attaches it to an actor; each node is
`{"text": str, "choices": [(label, next_node_or_None), ...], "sets": [flag, ...]}`. `talk to <actor>` then opens
the tree at the root, listing numbered choices; `choose <n>` (also `say <n>`, `pick <n>`) follows one, and a
choice leading to None ends the talk. Visiting a node sets its `sets` flags (`flag_set`). Moving away from the
actor, or `leave talk`, ends the conversation. Importing registers `choose`, `say`, `pick` and `leave`.
"""
from __future__ import annotations

from typing import Any

from .actors import Actor, find_actor_in
from .parser import Command
from .verbs import Context, registry
from .world import World

Node = dict[str, Any]


def _trees(world: World) -> dict[str, dict[str, Node]]:
    return world.__dict__.setdefault("dialogue_trees", {})


def _roots(world: World) -> dict[str, str]:
    return world.__dict__.setdefault("dialogue_roots", {})


def _flags(world: World) -> set[str]:
    return world.__dict__.setdefault("dialogue_flags", set())


def _active(world: World) -> dict[str, str]:
    """{'actor': id, 'node': node id} for the running conversation, or {}."""
    return world.__dict__.setdefault("dialogue_active", {})


def add_tree(world: World, actor_id: str, nodes: dict[str, Node], root: str = "start") -> None:
    """Attach a tree to an actor, checking that every choice leads to a real node."""
    if root not in nodes:
        raise ValueError(f"missing root node: {root}")
    for name, node in nodes.items():
        for label, target in node.get("choices", []):
            if target is not None and target not in nodes:
                raise ValueError(f"node {name!r}: choice {label!r} leads to unknown node {target!r}")
    _trees(world)[actor_id] = nodes
    _roots(world)[actor_id] = root


def has_tree(world: World, actor_id: str) -> bool:
    return actor_id in _trees(world)


def flag_set(world: World, flag: str) -> bool:
    return flag in _flags(world)


def in_conversation(world: World) -> bool:
    return bool(_active(world))


def _show(world: World, actor: Actor, node_id: str) -> str:
    node = _trees(world)[actor.id][node_id]
    _flags(world).update(node.get("sets", []))
    lines = [node["text"]]
    choices = node.get("choices", [])
    if choices:
        _active(world).update({"actor": actor.id, "node": node_id})
        lines += [f"  {i}. {label}" for i, (label, _) in enumerate(choices, 1)]
    else:
        _active(world).clear()
    return "\n".join(lines)


def begin(world: World, actor: Actor) -> str:
    """Open the actor's tree at its root node."""
    _active(world).clear()
    return _show(world, actor, _roots(world)[actor.id])


def _valid(ctx: Context) -> tuple[Actor | None, str]:
    """The current conversation partner, ending the talk if they are no longer here."""
    state = _active(ctx.world)
    if not state:
        return None, "You aren't in a conversation."
    from .actors import get_actor
    actor = get_actor(ctx.world, state["actor"])
    if find_actor_in(ctx.world, ctx.player.location, actor.name) is None:
        state.clear()
        return None, f"{actor.name} is no longer here; the conversation is over."
    return actor, ""


@registry.register("choose", "say", "pick")
def choose(ctx: Context, cmd: Command) -> str:
    """'choose 2' - follow a numbered dialogue choice."""
    actor, err = _valid(ctx)
    if actor is None:
        return err
    state = _active(ctx.world)
    choices = _trees(ctx.world)[actor.id][state["node"]]["choices"]
    word = (cmd.noun or "").strip()
    if not word.isdigit() or not 1 <= int(word) <= len(choices):
        return f"Choose a number from 1 to {len(choices)}."
    label, target = choices[int(word) - 1]
    if target is None:
        state.clear()
        return f'You say: "{label}"\nThe conversation ends.'
    return f'You say: "{label}"\n' + _show(ctx.world, actor, target)


@registry.register("leave")
def leave(ctx: Context, cmd: Command) -> str:
    """'leave talk' - walk away from a conversation."""
    if not _active(ctx.world):
        return "You aren't in a conversation."
    _active(ctx.world).clear()
    return "You end the conversation."
