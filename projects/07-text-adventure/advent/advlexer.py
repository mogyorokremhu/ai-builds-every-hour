"""Section lexer for `.adv` world files (task 10.2).

Turns source text into a flat list of `Token`s that carry line numbers. It tracks
`key: |` multi-line blocks (continuation lines) but does not join them; the parser
(10.3/10.4) does that. Problems become INVALID tokens rather than exceptions so the
loader (10.6) can report every issue at once.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from .advformat import Line, LineKind, classify_line


@dataclass(frozen=True)
class Token:
    kind: LineKind
    line: int          # 1-based line number
    key: str = ""
    value: str = ""
    message: str = ""


def _starts_block(line: Line) -> bool:
    return line.kind is LineKind.PROPERTY and line.value == "|"


def iter_tokens(text: str) -> Iterator[Token]:
    """Yield one token per meaningful line; blank/comment lines outside blocks are skipped."""
    in_block = False
    for number, raw in enumerate(text.splitlines(), start=1):
        line = classify_line(raw, in_block=in_block)
        if line.kind is LineKind.CONTINUATION:
            yield Token(line.kind, number, value=line.value)
            continue
        in_block = False
        if line.kind in (LineKind.BLANK, LineKind.COMMENT):
            continue
        in_block = _starts_block(line)
        yield Token(line.kind, number, line.key, line.value, line.message)


def tokenize(text: str) -> list[Token]:
    """All tokens of `text` as a list."""
    return list(iter_tokens(text))


def group_sections(tokens: list[Token]) -> list[list[Token]]:
    """Split tokens into runs, each starting at a HEADER (or INCLUDE).

    Tokens before the first header form a leading run of their own (usually empty);
    the parser reports them as 'property outside a section'.
    """
    runs: list[list[Token]] = []
    current: list[Token] = []
    for tok in tokens:
        if tok.kind in (LineKind.HEADER, LineKind.INCLUDE):
            if current:
                runs.append(current)
            current = [tok]
        else:
            current.append(tok)
    if current:
        runs.append(current)
    return runs


def lex_errors(tokens: list[Token]) -> list[tuple[int, str]]:
    """(line, message) for every INVALID token and every stray continuation line."""
    out: list[tuple[int, str]] = []
    prev: Token | None = None
    for tok in tokens:
        if tok.kind is LineKind.INVALID:
            out.append((tok.line, tok.message))
        elif tok.kind is LineKind.CONTINUATION and (
            prev is None or not (prev.kind is LineKind.CONTINUATION or
                                 (prev.kind is LineKind.PROPERTY and prev.value == "|"))):
            out.append((tok.line, "text block without a 'key: |' line"))
        prev = tok
    return out
