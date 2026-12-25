"""NPCs for The Lighthouse Keeper (task 15.4): Maren's dialogue tree and Pip the thieving gull.

`install(game)` attaches Maren's branching conversation, her `ask about` topics, her gift/show
reactions, and Pip's gift rules. `pip_tick(ctx)` runs after every command: Pip steals a shiny
carried item from the shingle on the second turn you linger there with one, hiding it in his
roost at the bell tower, unless you have made friends by giving him the cork lifebuoy.
"""
from __future__ import annotations

from advent import dialogue, dialogue_trees, gifts

SHINY = ("rusty_key", "wick", "hand_lantern", "crank")
PIP_ROOM = "shingle"
ROOST = "bell_tower"

MAREN_TREE = {
    "start": {
        "text": "Maren grips your sleeve. \"Listen. There is not much time.\"",
        "choices": [
            ("What happened to you?", "story"),
            ("How do I light the lamp?", "lamp"),
            ("Can you walk?", "walk"),
            ("Rest. I will see to the lamp.", None),
        ],
    },
    "story": {
        "text": ("\"I climbed up to ring the bell when the gulls came off the cliff all at once. "
                 "I fell. My leg... I think it is broken. I dropped my flare in the roost and could not reach it.\""),
        "sets": ["maren_story"],
        "choices": [("Who is Pip?", "pip"), ("How do I light the lamp?", "lamp"), ("Back.", "start")],
    },
    "pip": {
        "text": ("\"A thief with one eye. He steals anything bright if you stand about on the shingle. "
                 "Give him the old cork lifebuoy from the sea cave and he will adore you.\""),
        "sets": ["maren_pip_tip"],
        "choices": [("Back.", "start")],
    },
    "lamp": {
        "text": ("\"You need three things: the brass wick from the cellar soaked in oil, the lens crank locked in my study "
                 "drawer, and a flame. The drawer code is the year the light was first lit. It is in my logbook.\""),
        "sets": ["maren_lamp_tip"],
        "choices": [("Where is the oil?", "oil"), ("Back.", "start")],
    },
    "oil": {
        "text": "\"The oil store off the kitchen. It is black as a coal sack in there. Take the hand lantern.\"",
        "sets": ["maren_oil_tip"],
        "choices": [("Back.", "start")],
    },
    "walk": {
        "text": ("\"Not a step. Light the lamp first; the ship cannot wait. "
                 "Then come back and we will see about getting me down.\""),
        "sets": ["maren_cannot_walk"],
        "choices": [("Back.", "start"), ("I will be quick.", None)],
    },
}

TOPICS = {
    "lamp": "\"The great lamp has been dark since the storm. Wick, oil, crank, flame. In that spirit.\"",
    "flare": "\"My flare! The gulls buried it in their roost. Ring the bell and they will flee.\"",
    "bell": "\"Three peals will rouse every gull on the point. Stand clear of the clapper.\"",
    "midnight": "\"A freighter is due at midnight. If the lamp is dark she will find the reef instead.\"",
    "pip": "\"Pip the gull. One eye, no manners. Keep your bright things out of his sight.\"",
    "ship": "\"The Alder Grace. Forty souls. Please hurry.\"",
    "logbook": "\"It lists every light-keeper since the first. The year it was lit is your drawer code.\"",
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def install(game) -> None:
    """Wire both NPCs into a built Lighthouse game."""
    w = game.ctx.world
    dialogue_trees.add_tree(w, "maren", MAREN_TREE)
    for topic, reply in TOPICS.items():
        dialogue.set_topic(w, "maren", topic, reply)
    gifts.set_gift(w, "maren", "oilskin",
                   "Maren pulls the oilskin over her shoulders. \"Thank you. I was shaking.\" She seems steadier.",
                   flag="maren_warm")
    gifts.set_show(w, "maren", "flare",
                   "Maren's eyes fill. \"My flare. You found it. Keep it safe.\"", flag="maren_flare_seen")
    gifts.set_show(w, "maren", "logbook",
                   "\"That is it. Read the first page, the year is there.\"", flag="maren_logbook_seen")
    gifts.set_gift(w, "pip", "lifebuoy",
                   "Pip hops onto the cork ring, fluffs his chest and croons. You are his friend now.",
                   flag="pip_friend")
    for iid in ("rusty_key", "wick", "crank", "hand_lantern"):
        gifts.set_gift(w, "pip", iid, "Pip pecks the shiny thing hopefully, then you snatch it back.",
                       accept=False)
    dialogue.set_topic(w, "pip", "shiny", "Pip only squawks, staring at your pockets.")
    w.__dict__["pip_watch"] = 0


def pip_tick(ctx) -> list[str]:
    """Called after each command; Pip steals a shiny item on the second shingle turn."""
    w, p = ctx.world, ctx.player
    if p.location != PIP_ROOM or "pip_friend" in _flags(w):
        w.__dict__["pip_watch"] = 0
        return []
    held = [i for i in SHINY if p.carrying(i)]
    if not held:
        w.__dict__["pip_watch"] = 0
        return []
    w.__dict__["pip_watch"] = w.__dict__.get("pip_watch", 0) + 1
    if w.__dict__["pip_watch"] == 1:
        return ["Pip's one eye fixes on your pockets. He edges closer."]
    item = held[0]
    p.inventory.remove(item)
    w.move_item(item, ROOST)
    w.__dict__["pip_watch"] = 0
    _flags(w).add("pip_stole")
    name = w.item(item).name
    return [f"Pip darts in, snatches your {name} and flaps off towards the bell tower roost."]
