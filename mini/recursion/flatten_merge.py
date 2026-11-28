"""Recursive helpers: deep flatten, deep merge of dicts, and nested depth. Self-checking demo."""
from __future__ import annotations
from typing import Any


def flatten(x: Any) -> list:
    """Flatten arbitrarily nested lists/tuples."""
    if isinstance(x, (list, tuple)):
        return [y for item in x for y in flatten(item)]
    return [x]


def deep_merge(a: dict, b: dict) -> dict:
    """Merge b into a copy of a; nested dicts merge recursively, b wins otherwise."""
    out = dict(a)
    for k, v in b.items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def depth(x: Any) -> int:
    """Nesting depth of lists (a flat list has depth 1, a non-list 0)."""
    return 0 if not isinstance(x, list) else 1 + max((depth(i) for i in x), default=0)


if __name__ == "__main__":
    assert flatten([1, [2, (3, [4])], 5]) == [1, 2, 3, 4, 5]
    assert deep_merge({"a": {"x": 1, "y": 2}, "b": 1}, {"a": {"y": 3}, "c": 4}) == {"a": {"x": 1, "y": 3}, "b": 1, "c": 4}
    assert depth([1, [2, [3]]]) == 3 and depth(5) == 0
    print("ok")
