"""Nested containment descriptions (task 4.5).

Describes what a container or supporter holds, recursing into visible
containers ("a box containing a pouch containing a coin"), with a depth
limit and cycle protection.
"""
from __future__ import annotations

from typing import Callable

from .containers import Container
from .items import Item
from .supporters import Supporter
from .textwrap_utils import sentence_list

MAX_DEPTH = 3


def holder_contents(item: Item) -> list[str]:
    """Ids held by a Container/Supporter, or [] for ordinary items."""
    if isinstance(item, (Container, Supporter)):
        return list(item.contents)
    return []


def _visible(item: Item) -> bool:
    return not isinstance(item, Container) or item.contents_visible


def nested_phrase(item: Item, lookup: Callable[[str], Item], depth: int = 0,
                  seen: frozenset[str] = frozenset()) -> str:
    """Item listing plus a recursive clause for what it holds."""
    base = item.listing()
    kids = holder_contents(item)
    if not kids or not _visible(item) or depth >= MAX_DEPTH or item.id in seen:
        return base
    seen = seen | {item.id}
    parts = [nested_phrase(lookup(k), lookup, depth + 1, seen) for k in kids]
    verb = "on which" if isinstance(item, Supporter) else "containing"
    if isinstance(item, Supporter):
        return f"{base} (on which {sentence_list(parts)} rests)"
    return f"{base} ({verb} {sentence_list(parts)})"


def count_nested(item: Item, lookup: Callable[[str], Item],
                 seen: frozenset[str] = frozenset()) -> int:
    """Total number of items held anywhere inside `item`, including hidden ones."""
    if item.id in seen:
        return 0
    seen = seen | {item.id}
    total = 0
    for k in holder_contents(item):
        total += 1 + count_nested(lookup(k), lookup, seen)
    return total


def examine_nested(item: Item, lookup: Callable[[str], Item]) -> str:
    """Full examine text for any item, with nested contents described."""
    if not isinstance(item, (Container, Supporter)):
        return item.examine()
    if isinstance(item, Container):
        text = f"{item.description} It is {item.state_text()}."
        if not item.contents_visible:
            return text
        if not item.contents:
            return text + " It is empty."
        lead = " It contains "
    else:
        text = item.description
        if not item.contents:
            return text
        lead = " On it you see "
    parts = [nested_phrase(lookup(k), lookup, 1, frozenset({item.id})) for k in item.contents]
    return text + lead + sentence_list(parts) + "."
