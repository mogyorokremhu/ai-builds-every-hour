"""AST visitor and walker helpers (task 2.5)."""
from __future__ import annotations

from dataclasses import fields
from typing import Callable, Iterator, Optional

from . import ast as A


def children(node: A.Node) -> Iterator[A.Node]:
    """Yield the direct child nodes of `node`, flattening tuples (including nested ones)."""
    def flat(value):
        if isinstance(value, A.Node):
            yield value
        elif isinstance(value, tuple):
            for v in value:
                yield from flat(v)

    for f in fields(node):
        yield from flat(getattr(node, f.name))


def walk(node: A.Node) -> Iterator[A.Node]:
    """Depth-first, pre-order iteration over `node` and all descendants."""
    yield node
    for child in children(node):
        yield from walk(child)


def find_all(node: A.Node, kind) -> list:
    """All descendants (and node itself) that are instances of `kind`."""
    return [n for n in walk(node) if isinstance(n, kind)]


def referenced_columns(node: A.Node) -> list[str]:
    """Distinct column names used, in first-seen order (qualified as table.name when given)."""
    seen: list[str] = []
    for c in find_all(node, A.Column):
        key = f"{c.table}.{c.name}" if c.table else c.name
        if key not in seen:
            seen.append(key)
    return seen


def contains_aggregate(node: A.Node, names=("COUNT", "SUM", "AVG", "MIN", "MAX")) -> bool:
    """True if any function call in the tree is an aggregate."""
    return any(f.name.upper() in names for f in find_all(node, A.FunctionCall))


def depth(node: A.Node) -> int:
    """Height of the tree; a leaf has depth 1."""
    return 1 + max((depth(c) for c in children(node)), default=0)


class Visitor:
    """Dispatches to `visit_<ClassName>`; falls back to `generic_visit`, which visits children."""

    def visit(self, node: A.Node):
        method = getattr(self, "visit_" + type(node).__name__, self.generic_visit)
        return method(node)

    def generic_visit(self, node: A.Node):
        for child in children(node):
            self.visit(child)


class Transformer:
    """Rebuilds the tree bottom-up. `visit_<Name>` gets a node whose children are already
    transformed and returns a replacement (or the node itself)."""

    def visit(self, node: A.Node) -> A.Node:
        new = self._rebuild(node)
        method = getattr(self, "visit_" + type(new).__name__, None)
        return method(new) if method else new

    def _rebuild(self, node: A.Node) -> A.Node:
        changes = {}
        for f in fields(node):
            value = getattr(node, f.name)
            new = self._map(value)
            if new is not value:
                changes[f.name] = new
        if not changes:
            return node
        return type(node)(**{f.name: changes.get(f.name, getattr(node, f.name)) for f in fields(node)})

    def _map(self, value):
        if isinstance(value, A.Node):
            return self.visit(value)
        if isinstance(value, tuple):
            items = tuple(self._map(v) for v in value)
            return items if any(a is not b for a, b in zip(items, value)) else value
        return value


def transform(node: A.Node, fn: Callable[[A.Node], Optional[A.Node]]) -> A.Node:
    """Apply `fn` to every node bottom-up; if it returns None the node is kept."""
    class _T(Transformer):
        def visit(self, n):
            new = self._rebuild(n)
            out = fn(new)
            return new if out is None else out
    return _T().visit(node)
