"""Ysolde Marrow's dialogue and the overdue-book gift for the Sunken Library (task 17.4).

`build_game()` returns the light-puzzle game with Ysolde's branching conversation, her `ask about`
topics and her gift/show reactions installed. Returning the **overdue book** (found in the bindery)
settles her debt: she gives you the **pool key** (if it is not already in your pack) and the flag
`ysolde_rest` is set for the endings. Showing her the Codex or the torn ledger earns a remark.
"""
from __future__ import annotations

import importlib

import lib_puzzles
from advent import dialogue, dialogue_trees, gifts

for _m in ("dialogue_trees", "gifts"):
    importlib.import_module(f"advent.{_m}")

YSOLDE = "ysolde"
BOOK = "overdue_book"
KEY = "pool_key"

YSOLDE_TREE = {
    "start": {
        "text": "Ysolde's hair drifts as she regards you. \"You are dry. That is rare in here. What do you want?\"",
        "choices": [
            ("What happened to the library?", "flood"),
            ("Who are you?", "who"),
            ("I need to reach the vault.", "vault"),
            ("Never mind.", None),
        ],
    },
    "flood": {
        "text": ("\"The river rose in one night. I stayed to carry the Codex of Tides up to the bell tower and "
                 "the stairs went under before I did. It is still down there, in the glass case.\""),
        "sets": ["ysolde_flood"],
        "choices": [("What was your last day like?", "lastday"), ("Back.", "start")],
    },
    "lastday": {
        "text": ("\"Ordinary, until the bells. I had a book of tide poems out on my desk, due back to the bindery "
                 "since 1923. I never returned it. A librarian with an overdue book. Imagine.\""),
        "sets": ["ysolde_book_known"],
        "choices": [("Where is it now?", "bookwhere"), ("Back.", "start")],
    },
    "bookwhere": {
        "text": "\"The bindery, I think. Under the press. Bring it back and I will think kindly of you.\"",
        "sets": ["ysolde_book_hint"],
        "choices": [("Back.", "start")],
    },
    "who": {
        "text": "\"Ysolde Marrow. Head librarian, late of this parish. Mind the books; some of them are overdue.\"",
        "sets": ["ysolde_name"],
        "choices": [("Back.", "start")],
    },
    "vault": {
        "text": ("\"Down the reading pool, and only with a steady flame. Matches drown. And there is a green key "
                 "that opens the archive alcove. I would pay a fine to see my book returned first.\""),
        "sets": ["ysolde_vault_tip"],
        "choices": [("Back.", "start"), ("I will find your book.", None)],
    },
}

TOPICS = {
    "codex": "\"The Codex of Tides. Bronze clasps, salt light. Carry it out and the river forgets its grudge.\"",
    "book": "\"Tide poems, a slim volume. The slip says 1923. Do not tell the Board.\"",
    "key": "\"A green key shaped like a fish. I kept it on my ring; it lies in the archive alcove now.\"",
    "ferryman": "\"He never speaks. He takes one payment and it is not coin.\"",
    "water": "\"It rises when it likes. The bell slows it. That is all I will say.\"",
    "overdue": "\"Everything in this place is overdue, dear, including me.\"",
}

THANKS = ("Ysolde clasps the little book with both hands, and for a moment her face is almost warm. \"1923. "
          "Oh, you wonderful reader. The fine is forgiven.\"")
KEY_LINE = "She slips a green fish-shaped key from her ring and presses it into your palm."


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def install(game) -> None:
    """Attach Ysolde's tree, topics and gift rules to a built Library game."""
    w = game.ctx.world
    dialogue_trees.add_tree(w, YSOLDE, YSOLDE_TREE)
    for topic, reply in TOPICS.items():
        dialogue.set_topic(w, YSOLDE, topic, reply)
    gifts.set_gift(w, YSOLDE, BOOK, THANKS, flag="ysolde_rest")
    gifts.set_show(w, YSOLDE, "codex", "\"You found it. Keep it dry and keep it moving.\"", flag="ysolde_saw_codex")
    gifts.set_show(w, YSOLDE, "torn_ledger", "\"My handwriting! The ink ran, but the key word is still there.\"",
                   flag="ysolde_saw_ledger")
    gifts.set_show(w, YSOLDE, BOOK, "She reaches for it, then draws her hand back. \"Give it, do not show it.\"")


def ysolde_tick(ctx) -> list[str]:
    """After a command: once the book is returned, hand over the pool key (once)."""
    w, p = ctx.world, ctx.player
    if "ysolde_rest" not in _flags(w) or "ysolde_key_given" in _flags(w):
        return []
    _flags(w).add("ysolde_key_given")
    if p.carrying(KEY):
        return []
    for box in w.items.values():  # take the key out of any container it sits in
        contents = getattr(box, "contents", None)
        if contents and KEY in contents:
            contents.remove(KEY)
    p.inventory.append(KEY)
    w.item_location[KEY] = None
    return [KEY_LINE]


class NpcLibraryGame(lib_puzzles.LibraryGame):
    """Library game that lets Ysolde react after each command."""

    def submit(self, line: str) -> str:
        reply = super().submit(line)
        extra = ysolde_tick(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> NpcLibraryGame:
    base = lib_puzzles.build_game()
    base.__class__ = NpcLibraryGame
    install(base)
    return base
