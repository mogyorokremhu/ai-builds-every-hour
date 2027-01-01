"""AST equality and S-expression dump (task 2.6)."""
from __future__ import annotations

from dataclasses import fields
from typing import Optional

from . import ast as A


def _atom(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return repr(value)


def _format(value) -> str:
    if isinstance(value, A.Node):
        return to_sexpr(value)
    if isinstance(value, tuple):
        return "(" + " ".join(_format(v) for v in value) + ")"
    return _atom(value)


def to_sexpr(node: A.Node, *, indent: Optional[int] = None) -> str:
    """Compact S-expression, e.g. `(BinaryOp "+" (Column "a") (Literal 1))`.

    Default-valued fields (None, False, empty tuples) are omitted to keep dumps short.
    With `indent`, each nested node goes on its own line.
    """
    if indent is None:
        return _flat(node)
    return _pretty(node, 0, indent)


def _parts(node: A.Node) -> list:
    if isinstance(node, A.Literal):
        return [node.value]  # a literal's value is always shown, even NULL/FALSE
    out = []
    for f in fields(node):
        v = getattr(node, f.name)
        if v is None or v is False or v == ():
            continue
        out.append(v)
    return out


def _flat(node: A.Node) -> str:
    return "(" + " ".join([type(node).__name__] + [_format(v) for v in _parts(node)]) + ")"


def _pretty(value, depth: int, step: int) -> str:
    pad = " " * (depth * step)
    if isinstance(value, A.Node):
        flat = _flat(value)
        if len(flat) + len(pad) <= 60:
            return flat
        inner = "\n".join(" " * ((depth + 1) * step) + _pretty(p, depth + 1, step) for p in _parts(value))
        return "(" + type(value).__name__ + ("\n" + inner if inner else "") + ")"
    if isinstance(value, tuple):
        return "(" + " ".join(_pretty(v, depth + 1, step) for v in value) + ")"
    return _atom(value)


def structural_equal(a, b) -> bool:
    """Strict structural equality: unlike `==`, 1, 1.0 and True are all different literals."""
    if isinstance(a, A.Node) or isinstance(b, A.Node):
        if type(a) is not type(b):
            return False
        return all(structural_equal(getattr(a, f.name), getattr(b, f.name)) for f in fields(a))
    if isinstance(a, tuple) and isinstance(b, tuple):
        return len(a) == len(b) and all(structural_equal(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def first_difference(a, b, path: str = "$") -> Optional[str]:
    """Path to the first place where two trees differ (None when equal); handy in test failures."""
    if structural_equal(a, b):
        return None
    if isinstance(a, A.Node) and type(a) is type(b):
        for f in fields(a):
            d = first_difference(getattr(a, f.name), getattr(b, f.name), f"{path}.{f.name}")
            if d:
                return d
    if isinstance(a, tuple) and isinstance(b, tuple):
        for i, (x, y) in enumerate(zip(a, b)):
            d = first_difference(x, y, f"{path}[{i}]")
            if d:
                return d
        return f"{path} (length {len(a)} vs {len(b)})"
    return f"{path}: {_format(a)} != {_format(b)}"
