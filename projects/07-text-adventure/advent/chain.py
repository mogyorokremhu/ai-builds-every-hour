"""Command chaining: 'take lamp then go north' runs two commands in order (task 13.5).

`split_chain` cuts a raw line at 'then', ';' or a sentence-ending '.'; `run_chain` feeds each
piece to a runner and stops early when a piece fails (unknown word, "can't", question asked).
"""
from __future__ import annotations

import re
from typing import Callable

_SEP = re.compile(r"\s*(?:;|,\s*then\b|\bthen\b|\.\s+|\.$|\band then\b)\s*", re.IGNORECASE)
MAX_STEPS = 8
_FAIL_MARKERS = ("can't", "cannot", "don't know", "not sure", "isn't", "aren't", "no such",
                 "which do you mean", "didn't understand", "i don't", "you can't", "nothing")


def split_chain(line: str) -> list[str]:
    """Split `line` into its sub-commands (a one-command line comes back as a 1-item list)."""
    parts = [p.strip() for p in _SEP.split(line.strip()) if p and p.strip()]
    return parts or [line.strip()]


def looks_failed(output: str) -> bool:
    """Heuristic: does this reply read like the command did not succeed?"""
    low = output.lower()
    return any(m in low for m in _FAIL_MARKERS)


def run_chain(parts: list[str], runner: Callable[[str], str]) -> str:
    """Run each part with `runner`, echoing '> part' headers; stop after the first failure."""
    if len(parts) > MAX_STEPS:
        return f"That's too many commands at once (limit {MAX_STEPS})."
    out: list[str] = []
    for i, part in enumerate(parts):
        reply = runner(part)
        out.append(f"> {part}\n{reply}")
        if looks_failed(reply) and i < len(parts) - 1:
            skipped = len(parts) - i - 1
            out.append(f"(Stopping — {skipped} later command{'s' if skipped != 1 else ''} not run.)")
            break
    return "\n".join(out)
