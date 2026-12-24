"""Lexer for the Advent scripting language (task 11.2). See SCRIPTING.md."""
from __future__ import annotations

from dataclasses import dataclass

from .script_spec import KEYWORDS


class LexError(Exception):
    """Raised for a character or string the lexer cannot read."""

    def __init__(self, message: str, line: int, col: int) -> None:
        super().__init__(f"{line}:{col}: {message}")
        self.message, self.line, self.col = message, line, col


@dataclass(frozen=True)
class Token:
    """One token. kind: NUM STR IDENT KW OP LPAREN RPAREN COLON NEWLINE INDENT DEDENT EOF."""
    kind: str
    value: object
    line: int
    col: int


_TWO = ("==", "!=", "<=", ">=")
_ONE = "+-*/%<>"
_ESC = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


def _read_string(text: str, i: int, line: int, col: int) -> tuple[str, int]:
    out: list[str] = []
    j = i + 1
    while j < len(text):
        c = text[j]
        if c == '"':
            return "".join(out), j + 1
        if c == "\\":
            j += 1
            if j >= len(text) or text[j] not in _ESC:
                raise LexError("bad escape in string", line, col + (j - i))
            out.append(_ESC[text[j]])
        else:
            out.append(c)
        j += 1
    raise LexError("unterminated string", line, col)


def _scan_line(text: str, line: int, offset: int) -> list[Token]:
    toks: list[Token] = []
    i = 0
    while i < len(text):
        c, col = text[i], i + 1 + offset
        if c == " ":
            i += 1
        elif c == "#":
            break
        elif c == '"':
            s, i = _read_string(text, i, line, col)
            toks.append(Token("STR", s, line, col))
        elif c.isdigit():
            j = i
            while j < len(text) and text[j].isdigit():
                j += 1
            toks.append(Token("NUM", int(text[i:j]), line, col))
            i = j
        elif c.isalpha() or c == "_":
            j = i
            while j < len(text) and (text[j].isalnum() or text[j] == "_"):
                j += 1
            word = text[i:j]
            toks.append(Token("KW" if word in KEYWORDS else "IDENT", word, line, col))
            i = j
        elif text[i:i + 2] in _TWO:
            toks.append(Token("OP", text[i:i + 2], line, col))
            i += 2
        elif c in _ONE:
            toks.append(Token("OP", c, line, col))
            i += 1
        elif c == "=":
            toks.append(Token("OP", "=", line, col))
            i += 1
        elif c == "(":
            toks.append(Token("LPAREN", c, line, col))
            i += 1
        elif c == ")":
            toks.append(Token("RPAREN", c, line, col))
            i += 1
        elif c == ":":
            toks.append(Token("COLON", c, line, col))
            i += 1
        else:
            raise LexError(f"unexpected character {c!r}", line, col)
    return toks


def tokenize(source: str, indent: int = 4) -> list[Token]:
    """Turn script source into tokens with NEWLINE/INDENT/DEDENT; blank and comment lines are skipped."""
    toks: list[Token] = []
    levels = [0]
    for n, raw in enumerate(source.splitlines(), 1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise LexError("tabs are not allowed in indentation", n, 1)
        body = raw.lstrip(" ")
        if not body or body.startswith("#"):
            continue
        width = len(raw) - len(body)
        if width % indent:
            raise LexError(f"indentation must be a multiple of {indent}", n, 1)
        level = width // indent
        if level > levels[-1]:
            if level != levels[-1] + 1:
                raise LexError("indentation jumps more than one level", n, 1)
            levels.append(level)
            toks.append(Token("INDENT", level, n, 1))
        while level < levels[-1]:
            levels.pop()
            toks.append(Token("DEDENT", level, n, 1))
        if level != levels[-1]:
            raise LexError("inconsistent dedent", n, 1)
        toks.extend(_scan_line(body, n, width))
        toks.append(Token("NEWLINE", None, n, len(raw) + 1))
    last = toks[-1].line if toks else 1
    while len(levels) > 1:
        levels.pop()
        toks.append(Token("DEDENT", 0, last, 1))
    toks.append(Token("EOF", None, last, 1))
    return toks
