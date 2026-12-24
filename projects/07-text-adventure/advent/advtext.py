"""Paragraph handling for multi-line `.adv` blocks (task 10.4).

A `key: |` block arrives from the parser as raw lines joined with newlines. For prose keys
(`description`, `intro`, `greeting`) we reflow it:

* consecutive lines are joined with a single space (hard-wrapped source -> one paragraph),
* a blank line separates paragraphs (kept as ``\\n\\n``),
* a line ending in ``\\`` forces a line break inside the paragraph,
* a line starting with ``!`` is kept verbatim (its own line, no reflow) for ASCII art or lists,
* ``\\|`` is not special; trailing whitespace is always dropped.
"""
from __future__ import annotations

PROSE_KEYS = frozenset({"description", "intro", "greeting"})


def reflow(text: str) -> str:
    """Reflow a raw block into paragraphs separated by blank lines."""
    paragraphs: list[list[str]] = [[]]
    for raw in text.split("\n"):
        line = raw.rstrip()
        if not line:
            if paragraphs[-1]:
                paragraphs.append([])
            continue
        paragraphs[-1].append(line)
    out: list[str] = []
    for lines in paragraphs:
        if not lines:
            continue
        out.append(_join_paragraph(lines))
    return "\n\n".join(out)


def _join_paragraph(lines: list[str]) -> str:
    result = ""
    pending_break = True  # nothing to join onto yet
    for line in lines:
        if line.startswith("!"):
            result += ("\n" if result else "") + line[1:]
            pending_break = True
            continue
        hard = line.endswith("\\")
        body = (line[:-1].rstrip() if hard else line).strip()
        if result and not pending_break:
            result += " "
        elif result and pending_break:
            result += "\n"
        result += body
        pending_break = hard
    return result


def count_paragraphs(text: str) -> int:
    """Number of blank-line separated paragraphs in already-reflowed text."""
    return len([p for p in text.split("\n\n") if p.strip()])


def first_sentence(text: str) -> str:
    """First sentence of a description (up to the first . ! or ? followed by space/end)."""
    flat = " ".join(text.split())
    for i, ch in enumerate(flat):
        if ch in ".!?" and (i + 1 == len(flat) or flat[i + 1] == " "):
            return flat[: i + 1]
    return flat
