"""Progressive hint system (task 14.6).

A world declares `HintTopic`s: a question the player might be stuck on, plus an ordered list of
hints that go from a nudge to the full answer. `hint` lists the topics that are currently
relevant (optionally tied to a room, and hidden once the player has obtained the item that
solves them); `hint 2` or `hint lamp` reveals the *next* unseen step of that topic, one at a
time. `hints off` disables the system, and the total number of steps revealed is tracked so a
final screen can mention it.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .parser import Command
from .verbs import Context, registry


@dataclass
class HintTopic:
    id: str
    question: str
    steps: list[str]
    room: str | None = None
    solved_by: str | None = None  # item id: topic is solved once the player carries it
    keywords: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.steps:
            raise ValueError("a hint topic needs at least one step")


@dataclass
class HintBook:
    topics: dict[str, HintTopic] = field(default_factory=dict)
    seen: dict[str, int] = field(default_factory=dict)
    enabled: bool = True


def _book(world) -> HintBook:
    return world.__dict__.setdefault("hintbook", HintBook())


def add_topic(ctx: Context, topic: HintTopic) -> HintTopic:
    book = _book(ctx.world)
    if topic.id in book.topics:
        raise ValueError(f"hint topic {topic.id!r} already exists")
    if topic.solved_by:
        ctx.world.item(topic.solved_by)  # KeyError if unknown
    book.topics[topic.id] = topic
    return topic


def hints_used(world) -> int:
    """Total hint steps revealed so far."""
    return sum(_book(world).seen.values())


def available(ctx: Context) -> list[HintTopic]:
    """Topics relevant right now: unsolved and (if room-bound) in the player's room."""
    out = []
    for t in _book(ctx.world).topics.values():
        if t.solved_by and ctx.player.carrying(t.solved_by):
            continue
        if t.room and t.room != ctx.player.location:
            continue
        out.append(t)
    return out


def _pick(topics: list[HintTopic], phrase: str) -> HintTopic | None:
    phrase = phrase.strip().lower()
    if phrase.isdigit():
        n = int(phrase)
        return topics[n - 1] if 1 <= n <= len(topics) else None
    for t in topics:
        words = (t.id, *t.keywords, *t.question.lower().replace("?", "").split())
        if phrase and phrase in (w.lower() for w in words if len(w) > 2):
            return t
    return None


def reveal(ctx: Context, topic: HintTopic) -> str:
    book = _book(ctx.world)
    n = book.seen.get(topic.id, 0)
    if n >= len(topic.steps):
        return f"That's all the help there is on this: {topic.steps[-1]}"
    book.seen[topic.id] = n + 1
    tail = "" if n + 1 == len(topic.steps) else " (ask again for more)"
    return f"Hint {n + 1} of {len(topic.steps)}: {topic.steps[n]}{tail}"


@registry.register("hint")
def hint(ctx: Context, cmd: Command) -> str:
    book = _book(ctx.world)
    if not book.topics:
        return "There are no hints for this adventure."
    if not book.enabled:
        return "Hints are switched off. Type 'hints on' to enable them."
    topics = available(ctx)
    if not topics:
        return "Nothing seems to be puzzling you right now."
    phrase = " ".join(p for p in (cmd.noun, cmd.indirect) if p)
    if phrase in ("on", "off"):
        return hints_switch(ctx, phrase)
    if not phrase:
        if len(topics) == 1:
            return reveal(ctx, topics[0])
        lines = [f"{i}. {t.question} [{book.seen.get(t.id, 0)}/{len(t.steps)}]"
                 for i, t in enumerate(topics, 1)]
        return "What do you need help with? Type 'hint N'.\n" + "\n".join(lines)
    chosen = _pick(topics, phrase)
    if chosen is None:
        return f"No hint topic matches '{phrase}'. Type 'hint' for the list."
    return reveal(ctx, chosen)


def hints_switch(ctx: Context, state: str) -> str:
    _book(ctx.world).enabled = state == "on"
    return "Hints are now on." if state == "on" else "Hints are now off."


@registry.register("hints")
def hints(ctx: Context, cmd: Command) -> str:
    word = (cmd.noun or "").strip().lower()
    if word in ("on", "off"):
        return hints_switch(ctx, word)
    if word == "used":
        n = hints_used(ctx.world)
        return f"You have used {n} hint{'s' if n != 1 else ''}."
    book = _book(ctx.world)
    if not book.enabled:
        return "Hints are switched off. Type 'hints on' to enable them."
    return hint(ctx, cmd)
