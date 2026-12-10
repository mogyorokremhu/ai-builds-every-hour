"""Persistence of pending reminder jobs: snapshot to JSON, restore after a restart.

Timers hold callbacks and cannot be serialised, so we store the plain reminder data and
re-arm fresh timers on restore. Reminders that came due while the bot was down are either
fired right away (``missed="fire"``) or dropped (``missed="drop"``).
"""
from __future__ import annotations

import json
import os
import tempfile

from .reminders import Reminder, ReminderPlugin

VERSION = 1


def snapshot(plugin: ReminderPlugin) -> dict:
    """Return a JSON-safe dict describing every pending reminder."""
    items = [
        {"id": r.id, "user_id": r.user_id, "user_mention": r.user_mention,
         "channel_id": r.channel_id, "text": r.text, "due": r.due}
        for r in sorted(plugin.reminders.values(), key=lambda r: r.id)
    ]
    return {"version": VERSION, "next_id": plugin._next_id, "reminders": items}


def restore(plugin: ReminderPlugin, data: dict, missed: str = "fire") -> int:
    """Re-arm reminders from a snapshot; returns how many were scheduled.

    Existing reminders on the plugin are cancelled first. Ids are preserved so users'
    ``!unremind <id>`` keeps working across restarts.
    """
    if missed not in ("fire", "drop"):
        raise ValueError("missed must be 'fire' or 'drop'")
    if data.get("version") != VERSION:
        raise ValueError(f"unsupported snapshot version: {data.get('version')!r}")
    for r in plugin.reminders.values():
        if r.timer:
            r.timer.cancel()
    plugin.reminders.clear()
    now = plugin.timers.clock.now()
    count = 0
    for item in data["reminders"]:
        if missed == "drop" and item["due"] <= now:
            continue
        r = Reminder(item["id"], item["user_id"], item["user_mention"], item["channel_id"],
                     item["text"], item["due"])
        r.timer = plugin.timers.call_at(r.due, plugin._fire, r.id, name=f"reminder:{r.id}")
        plugin.reminders[r.id] = r
        count += 1
    ids = [item["id"] for item in data["reminders"]]
    plugin._next_id = max([data.get("next_id", 1), *(i + 1 for i in ids)])
    return count


class JobStore:
    """Saves reminder snapshots to a JSON file atomically (write temp, then rename)."""

    def __init__(self, path: str) -> None:
        self.path = path

    def save(self, plugin: ReminderPlugin) -> None:
        directory = os.path.dirname(os.path.abspath(self.path))
        fd, tmp = tempfile.mkstemp(dir=directory, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(snapshot(plugin), f, indent=2)
            os.replace(tmp, self.path)
        except BaseException:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise

    def load(self, plugin: ReminderPlugin, missed: str = "fire") -> int:
        """Restore from the file; a missing or corrupt file restores nothing (returns 0)."""
        try:
            with open(self.path, encoding="utf-8") as f:
                data = json.load(f)
            return restore(plugin, data, missed)
        except (FileNotFoundError, ValueError, KeyError, TypeError):
            return 0
