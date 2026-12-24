"""Save-format versioning and migration (task 9.4).

Every save carries `format` (an int). `migrate(data)` upgrades an older save one step at a time until it
reaches CURRENT_FORMAT, so old save files keep working after the format grows. Saves from a *newer*
format than this build understands are refused with a clear message instead of being half-loaded.

    data = migrate(json.loads(text))      # returns an upgraded copy, never mutates its argument
    describe_version(data)                # 'format 1 (needs upgrade)' / 'format 2 (current)'
"""
from __future__ import annotations

import copy
from typing import Callable

CURRENT_FORMAT = 2


def _v1_to_v2(data: dict) -> dict:
    """v2 adds a `meta` block (engine tag + save counter) and guarantees `extras` exists."""
    data["meta"] = {"engine": "advent", "migrated_from": 1}
    data.setdefault("extras", {})
    return data


MIGRATIONS: dict[int, Callable[[dict], dict]] = {1: _v1_to_v2}


def format_of(data: object) -> int:
    """The format number of a save, or raise ValueError if it has none."""
    if not isinstance(data, dict):
        raise ValueError("save is not a JSON object")
    fmt = data.get("format")
    if not isinstance(fmt, int) or isinstance(fmt, bool) or fmt < 1:
        raise ValueError("save has no valid format number")
    return fmt


def needs_migration(data: object) -> bool:
    return format_of(data) < CURRENT_FORMAT


def migrate(data: dict) -> dict:
    """Return a copy of `data` upgraded to CURRENT_FORMAT. Raises ValueError for unknown versions."""
    fmt = format_of(data)
    if fmt > CURRENT_FORMAT:
        raise ValueError(f"save format {fmt} is newer than this game understands ({CURRENT_FORMAT})")
    out = copy.deepcopy(data)
    while fmt < CURRENT_FORMAT:
        step = MIGRATIONS.get(fmt)
        if step is None:
            raise ValueError(f"no migration from save format {fmt}")
        out = step(out)
        fmt += 1
        out["format"] = fmt
    return out


def describe_version(data: object) -> str:
    try:
        fmt = format_of(data)
    except ValueError:
        return "unknown format"
    if fmt == CURRENT_FORMAT:
        return f"format {fmt} (current)"
    if fmt < CURRENT_FORMAT:
        return f"format {fmt} (needs upgrade)"
    return f"format {fmt} (too new)"
