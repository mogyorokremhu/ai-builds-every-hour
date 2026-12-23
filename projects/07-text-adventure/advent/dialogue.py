"""Conversation (task 7.2): `talk to <actor>` and `ask <actor> about <topic>`.

Actors answer from a topic table set with `set_topic(world, actor_id, topic, reply)`. A topic matches when the
player's words contain the topic key (so "ask mara about the old key" finds topic "key"). Unknown topics get the
actor's `shrug` line. `talk to` uses the actor's greeting (first meeting) and then a short hint listing the known
topics. Talking needs light and an actor in the room. Importing registers `talk`, `ask` (+ `speak`, `chat`, `question`).
"""
from __future__ import annotations

from .actors import Actor, find_actor_in
from .parser import Command
from .verbs import Context, registry
from .world import World

DEFAULT_SHRUG = "{name} shrugs. \"I can't help you with that.\""


def _topics(world: World) -> dict[str, dict[str, str]]:
    return world.__dict__.setdefault("actor_topics", {})


def _met(world: World) -> set[str]:
    return world.__dict__.setdefault("actors_met", set())


def set_topic(world: World, actor_id: str, topic: str, reply: str) -> None:
    """Teach an actor to answer `topic` with `reply` (topic is lower-cased)."""
    _topics(world).setdefault(actor_id, {})[topic.strip().lower()] = reply


def topics_of(world: World, actor_id: str) -> list[str]:
    return sorted(_topics(world).get(actor_id, {}))


def answer(world: World, actor: Actor, phrase: str) -> str:
    """The reply of `actor` to a free-form `phrase`."""
    words = set(phrase.lower().split())
    table = _topics(world).get(actor.id, {})
    # longest topic first so "old key" beats "key"
    for topic in sorted(table, key=lambda t: (-len(t.split()), t)):
        if set(topic.split()) <= words:
            return table[topic]
    return DEFAULT_SHRUG.format(name=actor.name)


def _find(ctx: Context, word: str):
    if not word:
        return None, "Whom do you mean?"
    from .darkness import can_see
    if not can_see(ctx.world, ctx.player):
        return None, "It is too dark to see anyone."
    actor = find_actor_in(ctx.world, ctx.player.location, word)
    if actor is None:
        return None, f"You don't see anyone called '{word}' here."
    return actor, ""


@registry.register("talk", "speak", "chat")
def talk(ctx: Context, cmd: Command) -> str:
    """'talk to mara' - greet an actor; mentions what you could ask about."""
    actor, err = _find(ctx, cmd.noun)
    if actor is None:
        return err if cmd.noun else "Talk to whom?"
    from .dialogue_trees import begin, has_tree
    if has_tree(ctx.world, actor.id):
        _met(ctx.world).add(actor.id)
        return begin(ctx.world, actor)
    met = _met(ctx.world)
    first = actor.id not in met
    met.add(actor.id)
    lines = [actor.greeting or f"{actor.name} nods at you."] if first else [f"{actor.name} listens."]
    topics = topics_of(ctx.world, actor.id)
    if topics:
        lines.append("You could ask about: " + ", ".join(topics) + ".")
    return "\n".join(lines)


@registry.register("ask", "question")
def ask(ctx: Context, cmd: Command) -> str:
    """'ask mara about key'."""
    if not cmd.noun:
        return "Ask whom?"
    actor, err = _find(ctx, cmd.noun)
    if actor is None:
        return err
    if not cmd.indirect or cmd.prep != "about":
        return f"Ask {actor.name} about what?"
    _met(ctx.world).add(actor.id)
    return answer(ctx.world, actor, cmd.indirect)
