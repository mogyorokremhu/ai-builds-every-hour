"""Output formatting and colour option (task 19.5).

`Style` turns plain game replies into width-wrapped, optionally ANSI-coloured text:
room titles bold, `Exits:` lines cyan, `[bracketed]` notes dim, score lines yellow.
Colour is off unless asked for (`always`) or detected (`auto`: a TTY and no NO_COLOR variable).
"""
from __future__ import annotations

import os
import re
import textwrap
from dataclasses import dataclass
from typing import TextIO

RESET = "\x1b[0m"
CODES = {"bold": "\x1b[1m", "dim": "\x1b[2m", "cyan": "\x1b[36m", "yellow": "\x1b[33m",
         "green": "\x1b[32m", "red": "\x1b[31m"}
MODES = ("auto", "always", "never")

_ANSI = re.compile(r"\x1b\[[0-9;]*m")
_TITLE = re.compile(r"^[A-Z][^.!?:,;]{0,40}$")


def strip_ansi(text: str) -> str:
    """Remove colour escape codes."""
    return _ANSI.sub("", text)


def colour_enabled(mode: str, stream: TextIO | None = None, env: dict[str, str] | None = None) -> bool:
    """Decide whether to colour: `always`/`never` are absolute, `auto` checks TTY and NO_COLOR."""
    if mode not in MODES:
        raise ValueError(f"colour mode must be one of {MODES}, got {mode!r}")
    if mode != "auto":
        return mode == "always"
    env = os.environ if env is None else env
    if env.get("NO_COLOR") or env.get("TERM") == "dumb":
        return False
    return bool(stream is not None and hasattr(stream, "isatty") and stream.isatty())


def paint(text: str, *names: str) -> str:
    """Wrap text in the named styles."""
    if not text:
        return text
    return "".join(CODES[n] for n in names) + text + RESET


@dataclass
class Style:
    """Reply formatter: `width` 0 keeps lines as they are, `colour` toggles escape codes."""

    width: int = 0
    colour: bool = False

    def line(self, text: str, first_of_block: bool = False) -> str:
        """Style one output line."""
        if not self.colour or not text.strip():
            return text
        if text.startswith("Exits:") or text.startswith("Obvious exits"):
            return paint(text, "cyan")
        if text.startswith("[") and text.rstrip().endswith("]"):
            return paint(text, "dim")
        if text.startswith("You have scored") or text.startswith("You quit with"):
            return paint(text, "yellow")
        if text.startswith("***"):
            return paint(text, "bold", "green")
        if first_of_block and _TITLE.match(text):
            return paint(text, "bold")
        return text

    def wrap_line(self, text: str) -> list[str]:
        """Wrap a long line to the width, keeping leading indentation."""
        if self.width <= 0 or len(text) <= self.width:
            return [text]
        indent = text[: len(text) - len(text.lstrip())]
        return textwrap.wrap(text, self.width, subsequent_indent=indent) or [text]

    def render(self, text: str) -> str:
        """Format a whole reply."""
        out: list[str] = []
        fresh = True
        for raw in text.split("\n"):
            if not raw.strip():
                out.append(raw)
                fresh = True
                continue
            for i, piece in enumerate(self.wrap_line(raw)):
                out.append(self.line(piece, first_of_block=fresh and i == 0))
            fresh = False
        return "\n".join(out)
