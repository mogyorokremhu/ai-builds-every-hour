"""Friendly syntax-error reporting for Advent scripts (task 11.6).

``format_error`` renders a ``ParseError``/``LexError`` with the offending source line and a caret.
``check_script`` parses a script and returns ``(rules, report)`` where ``report`` is "" on success.
"""
from __future__ import annotations

from .scriptexpr import ParseError
from .scriptlexer import LexError
from .scriptrules import Rule, parse_script


def format_error(source: str, err: ParseError | LexError, name: str = "script") -> str:
    """Render an error as ``name:line:col: message`` plus the source line and a ``^`` caret."""
    lines = source.splitlines()
    head = f"{name}:{err.line}:{err.col}: error: {err.message}"
    if not 1 <= err.line <= len(lines):
        return head
    text = lines[err.line - 1].expandtabs(4)
    gutter = f"{err.line:>4} | "
    caret = " " * (len(gutter) + max(err.col - 1, 0)) + "^"
    return "\n".join([head, gutter + text, caret])


def check_script(source: str, name: str = "script") -> tuple[tuple[Rule, ...], str]:
    """Parse ``source``; on a syntax error return no rules and a formatted report."""
    try:
        return parse_script(source), ""
    except (ParseError, LexError) as e:
        return (), format_error(source, e, name)
