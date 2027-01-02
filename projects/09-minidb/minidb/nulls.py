"""NULL semantics and SQL three-valued logic (TRUE / FALSE / UNKNOWN)."""
from __future__ import annotations

from enum import Enum
from typing import Any, Callable, Optional


class Tri(Enum):
    """A three-valued truth value; UNKNOWN is what NULL comparisons produce."""
    FALSE = 0
    UNKNOWN = 1
    TRUE = 2

    def __bool__(self) -> bool:  # guard against accidental `if tri:` misuse
        raise TypeError("Tri has no implicit truthiness; use is_true()")


def from_py(value: Optional[bool]) -> Tri:
    """Map a Python bool (or None for NULL) to Tri."""
    if value is None:
        return Tri.UNKNOWN
    return Tri.TRUE if value else Tri.FALSE


def to_py(t: Tri) -> Optional[bool]:
    """Map Tri back to a storable value: True, False or None."""
    return None if t is Tri.UNKNOWN else t is Tri.TRUE


def is_true(t: Tri) -> bool:
    """WHERE/HAVING/JOIN ON keep a row only when the predicate is exactly TRUE."""
    return t is Tri.TRUE


def not_(a: Tri) -> Tri:
    return Tri(2 - a.value)


def and_(a: Tri, b: Tri) -> Tri:
    return Tri(min(a.value, b.value))


def or_(a: Tri, b: Tri) -> Tri:
    return Tri(max(a.value, b.value))


def all_(items) -> Tri:
    """AND over many values; empty is TRUE."""
    result = Tri.TRUE
    for t in items:
        result = and_(result, t)
        if result is Tri.FALSE:
            break
    return result


def any_(items) -> Tri:
    """OR over many values; empty is FALSE."""
    result = Tri.FALSE
    for t in items:
        result = or_(result, t)
        if result is Tri.TRUE:
            break
    return result


def compare(op: str, left: Any, right: Any) -> Tri:
    """Null-propagating comparison: any NULL operand gives UNKNOWN."""
    if left is None or right is None:
        return Tri.UNKNOWN
    ops: dict[str, Callable[[Any, Any], bool]] = {
        "=": lambda a, b: a == b, "<>": lambda a, b: a != b,
        "<": lambda a, b: a < b, "<=": lambda a, b: a <= b,
        ">": lambda a, b: a > b, ">=": lambda a, b: a >= b,
    }
    if op not in ops:
        raise ValueError(f"unknown comparison operator {op!r}")
    return from_py(ops[op](left, right))


def arith(op: str, left: Any, right: Any) -> Any:
    """Null-propagating arithmetic; division by zero yields NULL-free error."""
    if left is None or right is None:
        return None
    if op == "+":
        return left + right
    if op == "-":
        return left - right
    if op == "*":
        return left * right
    if op == "/":
        if right == 0:
            raise ZeroDivisionError("division by zero")
        return left / right if isinstance(left, float) or isinstance(right, float) else left // right
    if op == "%":
        return left % right
    raise ValueError(f"unknown arithmetic operator {op!r}")


def is_null(value: Any) -> Tri:
    """IS NULL never returns UNKNOWN."""
    return from_py(value is None)


def coalesce(*values: Any) -> Any:
    """First non-NULL value, or NULL."""
    for v in values:
        if v is not None:
            return v
    return None


def nullif(a: Any, b: Any) -> Any:
    """NULL if a = b (and neither is NULL), else a."""
    return None if compare("=", a, b) is Tri.TRUE else a


def in_list(value: Any, items: list) -> Tri:
    """x IN (...): TRUE on a match, UNKNOWN if no match but a NULL is involved."""
    if not items:
        return Tri.FALSE
    return any_(compare("=", value, i) for i in items)


def between(value: Any, low: Any, high: Any) -> Tri:
    return and_(compare(">=", value, low), compare("<=", value, high))


def null_sort_key(value: Any, descending: bool = False):
    """Sort key placing NULLs first in ASC and last in DESC (as SQLite does)."""
    return (value is not None, value) if not descending else (value is None, value)
