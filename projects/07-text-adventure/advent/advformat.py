"""Definition of the `.adv` world-file format (see FORMAT.md) plus line classification.

This module is the single source of truth for section kinds, property keys and
the syntax of one physical line. The lexer (task 10.2) builds on `classify_line`.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum

FORMAT_VERSION = 1

#: section kind -> (needs an id after the keyword, allowed property keys)
SECTIONS: dict[str, tuple[bool, frozenset[str]]] = {
    "world": (False, frozenset({"title", "start", "author", "intro", "version"})),
    "room": (True, frozenset({"name", "description", "dark", "light"})),
    "item": (True, frozenset({"name", "aliases", "description", "portable", "weight",
                              "location", "locked", "key", "container", "open",
                              "worn", "light", "fuel"})),
    "actor": (True, frozenset({"name", "aliases", "description", "greeting", "location"})),
}

#: property key prefixes that take a suffix (`exit.north`)
PREFIXED_KEYS = frozenset({"exit"})

#: keys whose value is a comma-separated list
LIST_KEYS = frozenset({"aliases"})

#: keys whose value is yes/no
BOOL_KEYS = frozenset({"portable", "locked", "open", "dark", "light", "worn", "container"})

#: keys whose value is a whole number
INT_KEYS = frozenset({"weight", "fuel", "version"})

_ID_RE = r"[a-z][a-z0-9_]*"
_HEADER = re.compile(rf"^@([a-z]+)(?:\s+({_ID_RE}))?\s*$")
_PROP = re.compile(r"^([a-z]+(?:\.[a-z]+)?)\s*:\s?(.*)$")
_INCLUDE = re.compile(r"^@include\s+(\S.*?)\s*$")
_YES = {"yes", "true", "on"}
_NO = {"no", "false", "off"}


class LineKind(Enum):
    BLANK = "blank"
    COMMENT = "comment"
    HEADER = "header"
    INCLUDE = "include"
    PROPERTY = "property"
    CONTINUATION = "continuation"  # indented text inside a `|` block
    INVALID = "invalid"


@dataclass(frozen=True)
class Line:
    kind: LineKind
    key: str = ""      # section kind / property key / include path
    value: str = ""    # section id / property value / continuation text
    message: str = ""  # reason when INVALID


def classify_line(text: str, in_block: bool = False) -> Line:
    """Classify one physical line. `in_block` is true after a `key: |` property."""
    raw = text.rstrip("\r\n")
    if in_block:
        if raw.strip() == "":
            return Line(LineKind.CONTINUATION, value="")
        if raw.startswith("  "):
            return Line(LineKind.CONTINUATION, value=raw[2:])
    stripped = raw.strip()
    if stripped == "":
        return Line(LineKind.BLANK)
    if stripped.startswith("#"):
        return Line(LineKind.COMMENT, value=stripped[1:].strip())
    if raw[0] in " \t":
        return Line(LineKind.INVALID, message="unexpected indentation")
    m = _INCLUDE.match(raw)
    if m:
        return Line(LineKind.INCLUDE, key=m.group(1))
    m = _HEADER.match(raw)
    if m:
        kind, ident = m.group(1), m.group(2) or ""
        if kind not in SECTIONS:
            return Line(LineKind.INVALID, message=f"unknown section '@{kind}'")
        needs_id = SECTIONS[kind][0]
        if needs_id and not ident:
            return Line(LineKind.INVALID, message=f"@{kind} needs an id")
        if not needs_id and ident:
            return Line(LineKind.INVALID, message=f"@{kind} takes no id")
        return Line(LineKind.HEADER, key=kind, value=ident)
    if raw.startswith("@"):
        return Line(LineKind.INVALID, message="malformed section header")
    m = _PROP.match(raw)
    if m:
        return Line(LineKind.PROPERTY, key=m.group(1), value=m.group(2).strip())
    return Line(LineKind.INVALID, message="expected 'key: value'")


def key_allowed(section: str, key: str) -> bool:
    """Is `key` a legal property of `section`? (`exit.<dir>` counts for rooms.)"""
    if section not in SECTIONS:
        return False
    base, _, suffix = key.partition(".")
    if suffix:
        return base in PREFIXED_KEYS and section == "room" and bool(suffix)
    return base in SECTIONS[section][1]


def parse_bool(value: str) -> bool:
    """yes/true/on -> True, no/false/off -> False (ValueError otherwise)."""
    v = value.strip().lower()
    if v in _YES:
        return True
    if v in _NO:
        return False
    raise ValueError(f"expected yes/no, got {value!r}")


def parse_list(value: str) -> tuple[str, ...]:
    """'a, b ,c' -> ('a', 'b', 'c'); empty entries dropped."""
    return tuple(p.strip() for p in value.split(",") if p.strip())
