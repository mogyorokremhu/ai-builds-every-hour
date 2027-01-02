"""Type coercion and comparison rules: implicit casts, common types, ordering of values."""
from __future__ import annotations

from typing import Any, Optional

from .types import SqlType, TypeError_, type_of

_NUMERIC = (SqlType.INTEGER, SqlType.REAL)


def common_type(a: Optional[SqlType], b: Optional[SqlType]) -> Optional[SqlType]:
    """Type both operands are compared/combined in. NULL (None) adopts the other side.

    INTEGER with REAL widens to REAL; any other mix (e.g. TEXT vs INTEGER) is an error.
    """
    if a is None:
        return b
    if b is None or a is b:
        return a
    if a in _NUMERIC and b in _NUMERIC:
        return SqlType.REAL
    raise TypeError_(f"cannot compare {a.value} with {b.value}")


def cast(value: Any, target: SqlType) -> Any:
    """Explicit CAST(value AS target). NULL stays NULL; bad text raises TypeError_."""
    if value is None:
        return None
    src = type_of(value)
    if src is target:
        return value
    try:
        if target is SqlType.INTEGER:
            if src is SqlType.TEXT:
                return int(value.strip())
            return int(value)  # REAL truncates toward zero, BOOLEAN -> 0/1
        if target is SqlType.REAL:
            return float(value.strip()) if src is SqlType.TEXT else float(value)
        if target is SqlType.TEXT:
            if src is SqlType.BOOLEAN:
                return "true" if value else "false"
            return str(value)
        if target is SqlType.BOOLEAN:
            if src is SqlType.TEXT:
                low = value.strip().lower()
                if low in ("true", "t", "1", "yes"):
                    return True
                if low in ("false", "f", "0", "no"):
                    return False
                raise ValueError(low)
            return value != 0
    except (ValueError, OverflowError):
        raise TypeError_(f"cannot cast {value!r} to {target.value}") from None
    raise TypeError_(f"cannot cast {src.value} to {target.value}")


def coerce_pair(a: Any, b: Any) -> tuple[Any, Any]:
    """Bring two non-NULL-compatible values to their common type (NULLs pass through)."""
    t = common_type(type_of(a), type_of(b))
    if t is None:
        return a, b
    return cast(a, t), cast(b, t)


def compare_values(a: Any, b: Any) -> Optional[int]:
    """Three-way compare: -1, 0, 1, or None if either side is NULL. FALSE < TRUE, text by code point."""
    if a is None or b is None:
        return None
    x, y = coerce_pair(a, b)
    return (x > y) - (x < y)


def sort_key(value: Any) -> tuple:
    """Total-order key for ORDER BY: NULLs first, then by type-aware value (numbers together)."""
    if value is None:
        return (0, 0)
    t = type_of(value)
    if t is SqlType.BOOLEAN:
        return (1, int(value))
    if t in _NUMERIC:
        return (2, float(value))
    return (3, value)
