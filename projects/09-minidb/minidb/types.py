"""SQL type system: INTEGER, REAL, TEXT, BOOLEAN and value validation/casting."""
from __future__ import annotations

from enum import Enum
from typing import Any


class SqlType(Enum):
    INTEGER = "INTEGER"
    REAL = "REAL"
    TEXT = "TEXT"
    BOOLEAN = "BOOLEAN"


_ALIASES = {
    "INT": SqlType.INTEGER, "INTEGER": SqlType.INTEGER, "BIGINT": SqlType.INTEGER,
    "REAL": SqlType.REAL, "FLOAT": SqlType.REAL, "DOUBLE": SqlType.REAL,
    "TEXT": SqlType.TEXT, "VARCHAR": SqlType.TEXT, "STRING": SqlType.TEXT,
    "BOOLEAN": SqlType.BOOLEAN, "BOOL": SqlType.BOOLEAN,
}


class TypeError_(ValueError):
    """Raised when a value does not fit a column type."""


def parse_type(name: str) -> SqlType:
    """Resolve a type name or alias (case-insensitive) to a SqlType."""
    try:
        return _ALIASES[name.strip().upper()]
    except KeyError:
        raise TypeError_(f"unknown type {name!r}") from None


def type_of(value: Any) -> SqlType | None:
    """Return the SqlType of a Python value; None for NULL."""
    if value is None:
        return None
    if isinstance(value, bool):
        return SqlType.BOOLEAN
    if isinstance(value, int):
        return SqlType.INTEGER
    if isinstance(value, float):
        return SqlType.REAL
    if isinstance(value, str):
        return SqlType.TEXT
    raise TypeError_(f"unsupported Python value {value!r}")


def validate(value: Any, typ: SqlType) -> Any:
    """Check `value` fits `typ` (NULL always fits); INTEGER widens to REAL. Returns stored value."""
    if value is None:
        return None
    actual = type_of(value)
    if actual is typ:
        return value
    if typ is SqlType.REAL and actual is SqlType.INTEGER:
        return float(value)
    raise TypeError_(f"cannot store {actual.value} value {value!r} in {typ.value} column")
