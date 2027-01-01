"""Split a multi-statement SQL script into token lists, one per statement."""
from __future__ import annotations

from .lexer import tokenize
from .tokens import Token, TokenType


def split_tokens(src: str) -> list[list[Token]]:
    """Tokenize `src` and split at top-level ';'. Each statement ends with its own EOF token.

    Empty statements (e.g. ';;') are dropped. Semicolons inside strings or comments
    never split because the lexer has already consumed them.
    """
    stmts: list[list[Token]] = []
    cur: list[Token] = []
    for t in tokenize(src):
        if t.type is TokenType.EOF:
            break
        if t.type is TokenType.PUNCT and t.value == ";":
            if cur:
                stmts.append(cur + [Token(TokenType.EOF, "", t.line, t.col)])
                cur = []
        else:
            cur.append(t)
    if cur:
        last = cur[-1]
        stmts.append(cur + [Token(TokenType.EOF, "", last.line, last.col + len(last.value))])
    return stmts


def split_statements(src: str) -> list[str]:
    """Return the source text of each statement (without the trailing ';')."""
    lines = src.split("\n")

    def offset(t: Token) -> int:
        return sum(len(l) + 1 for l in lines[:t.line - 1]) + t.col - 1

    out: list[str] = []
    cur: list[Token] = []
    toks = [t for t in tokenize(src) if t.type is not TokenType.EOF]
    for idx, t in enumerate(toks + [None]):
        if t is None or (t.type is TokenType.PUNCT and t.value == ";"):
            if cur:
                start = offset(cur[0])
                end = offset(t) if t is not None else len(src)
                out.append(src[start:end].strip())
                cur = []
        else:
            cur.append(t)
    return out
