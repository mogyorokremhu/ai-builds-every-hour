"""Transcript recorder and golden-file comparison for scripted conversations.

``record(bot, source)`` runs a script and returns the transcript text; ``check_golden``
compares it with a stored ``.golden`` file and returns a unified diff (empty when equal).
Set ``update=True`` (or env ``CHATBOT_UPDATE_GOLDEN=1``) to rewrite the golden file.
"""
from __future__ import annotations

import difflib
import os
from pathlib import Path

from .bot import Bot
from .script import Result, parse_script, run_script


def record(bot: Bot, source: str) -> str:
    """Run script text against ``bot`` and return the normalised transcript."""
    return render(run_script(bot, parse_script(source)))


def render(result: Result) -> str:
    """Normalise a result: strip trailing spaces, end with one newline, append failures."""
    lines = [ln.rstrip() for ln in result.transcript]
    lines.extend(f"!! {f}" for f in result.failures)
    return "\n".join(lines) + "\n"


def diff(expected: str, actual: str, name: str = "golden") -> str:
    """Unified diff between two transcripts; empty string when identical."""
    return "".join(difflib.unified_diff(
        expected.splitlines(keepends=True), actual.splitlines(keepends=True),
        fromfile=f"{name} (expected)", tofile=f"{name} (actual)"))


def check_golden(path: str | Path, actual: str, update: bool | None = None) -> str:
    """Compare ``actual`` with the golden file at ``path``; return a diff ('' on match).

    A missing golden file is created and counts as a match.
    """
    path = Path(path)
    if update is None:
        update = os.environ.get("CHATBOT_UPDATE_GOLDEN") == "1"
    if update or not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8")
        return ""
    return diff(path.read_text(encoding="utf-8"), actual, path.name)
