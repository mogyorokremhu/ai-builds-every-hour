"""Typed argument converters: str -> int, user mention, duration, bool."""
from __future__ import annotations

import re
from typing import Any, Callable

from .parser import ParseError


class ConversionError(ParseError):
    """Raised when an argument cannot be converted to the wanted type."""


_MENTION = re.compile(r"^<@!?(\d+)>$")
_DURATION_PART = re.compile(r"(\d+)\s*([smhdw])", re.I)
_UNITS = {"s": 1, "m": 60, "h": 3600, "d": 86400, "w": 604800}
_TRUE = {"true", "yes", "y", "on", "1"}
_FALSE = {"false", "no", "n", "off", "0"}


def to_int(s: str) -> int:
    try:
        return int(s)
    except ValueError:
        raise ConversionError(f"{s!r} is not a whole number") from None


def to_bool(s: str) -> bool:
    v = s.strip().lower()
    if v in _TRUE:
        return True
    if v in _FALSE:
        return False
    raise ConversionError(f"{s!r} is not yes/no")


def to_user_id(s: str) -> int:
    """Accept ``<@123>``, ``<@!123>`` or a bare numeric id."""
    m = _MENTION.match(s)
    if m:
        return int(m.group(1))
    if s.isdigit():
        return int(s)
    raise ConversionError(f"{s!r} is not a user mention or id")


def to_duration(s: str) -> int:
    """Parse ``1h30m``, ``45s``, ``2d`` into seconds. A bare number means seconds."""
    s = s.strip()
    if s.isdigit():
        return int(s)
    total, pos = 0, 0
    compact = s.replace(" ", "")
    for m in _DURATION_PART.finditer(compact):
        if m.start() != pos:
            break
        total += int(m.group(1)) * _UNITS[m.group(2).lower()]
        pos = m.end()
    if not compact or pos != len(compact):
        raise ConversionError(f"{s!r} is not a duration (try 1h30m)")
    return total


def _to_float(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        raise ConversionError(f"{s!r} is not a number") from None


CONVERTERS: dict[Any, Callable[[str], Any]] = {
    int: to_int, bool: to_bool, str: str, float: _to_float,
}


def convert(value: str, annotation: Any) -> Any:
    """Convert using a registered converter; unannotated / unknown types stay str."""
    fn = CONVERTERS.get(annotation)
    return fn(value) if fn else value
