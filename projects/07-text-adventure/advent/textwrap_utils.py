"""Pretty text wrapping for room and item output."""
from __future__ import annotations

import textwrap

DEFAULT_WIDTH = 72


def wrap(text: str, width: int = DEFAULT_WIDTH) -> str:
    """Wrap prose, keeping blank-line paragraph breaks."""
    paras = [p.strip() for p in text.split("\n\n")]
    out = [textwrap.fill(" ".join(p.split()), width=width) for p in paras if p]
    return "\n\n".join(out)


def bullet_list(lines: list[str], width: int = DEFAULT_WIDTH, bullet: str = "- ") -> str:
    """Wrapped bullet list with hanging indent."""
    pad = " " * len(bullet)
    return "\n".join(textwrap.fill(s, width=width, initial_indent=bullet,
                                   subsequent_indent=pad) for s in lines)


def sentence_list(names: list[str]) -> str:
    """'a, b and c' style list."""
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


def banner(title: str, width: int = DEFAULT_WIDTH) -> str:
    """Centered title with an underline."""
    t = title.strip()
    return t.center(width).rstrip() + "\n" + ("=" * min(len(t), width)).center(width).rstrip()
