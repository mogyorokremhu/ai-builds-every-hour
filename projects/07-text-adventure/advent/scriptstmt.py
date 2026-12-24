"""Statement parser for the Advent scripting language (task 11.4).

Parses indented statement blocks (``say``, ``set``, ``inc``, ``dec``, ``move``, ``end`` and
``if``/``else``) from the token list of ``scriptlexer.tokenize``, reusing the expression parser.
"""
from __future__ import annotations

from dataclasses import dataclass

from .scriptexpr import Expr, ExprParser, ParseError
from .scriptlexer import Token, tokenize


@dataclass(frozen=True)
class Say:
    expr: Expr


@dataclass(frozen=True)
class Set:
    name: str
    expr: Expr


@dataclass(frozen=True)
class Inc:
    name: str
    delta: int  # +1 for inc, -1 for dec


@dataclass(frozen=True)
class Move:
    item: str
    room: str


@dataclass(frozen=True)
class Give:
    item: str


@dataclass(frozen=True)
class Score:
    expr: Expr


@dataclass(frozen=True)
class End:
    outcome: str  # "win" or "lose"


@dataclass(frozen=True)
class If:
    cond: Expr
    then: tuple["Stmt", ...]
    orelse: tuple["Stmt", ...] = ()


Stmt = Say | Set | Inc | Move | Give | Score | End | If


class StmtParser:
    """Parses statements starting at ``pos``."""

    def __init__(self, tokens: list[Token], pos: int = 0) -> None:
        self.toks, self.pos = tokens, pos

    @property
    def cur(self) -> Token:
        return self.toks[self.pos]

    def _err(self, msg: str) -> ParseError:
        return ParseError(msg, self.cur.line, self.cur.col)

    def _expr(self) -> Expr:
        p = ExprParser(self.toks, self.pos)
        e = p.parse()
        self.pos = p.pos
        return e

    def _ident(self, what: str) -> str:
        if self.cur.kind != "IDENT":
            raise self._err(f"expected {what}")
        name = str(self.cur.value)
        self.pos += 1
        return name

    def _eol(self) -> None:
        if self.cur.kind == "NEWLINE":
            self.pos += 1
        elif self.cur.kind not in ("EOF", "DEDENT"):
            raise self._err(f"unexpected {self.cur.value!r} after statement")

    def block(self) -> tuple[Stmt, ...]:
        """Parse NEWLINE INDENT stmt+ DEDENT (the colon was already consumed)."""
        if self.cur.kind != "NEWLINE":
            raise self._err("expected end of line after ':'")
        self.pos += 1
        if self.cur.kind != "INDENT":
            raise self._err("expected an indented block")
        self.pos += 1
        out: list[Stmt] = []
        while self.cur.kind not in ("DEDENT", "EOF"):
            out.append(self.statement())
        if self.cur.kind == "DEDENT":
            self.pos += 1
        return tuple(out)

    def statement(self) -> Stmt:
        t = self.cur
        if t.kind != "KW":
            raise self._err(f"expected a statement, got {t.value!r}")
        word = str(t.value)
        self.pos += 1
        if word == "say":
            s: Stmt = Say(self._expr())
        elif word == "set":
            name = self._ident("a variable name")
            if not (self.cur.kind == "OP" and self.cur.value == "="):
                raise self._err("expected '=' in set")
            self.pos += 1
            s = Set(name, self._expr())
        elif word in ("inc", "dec"):
            s = Inc(self._ident("a variable name"), 1 if word == "inc" else -1)
        elif word == "move":
            item = self._ident("an item name")
            if not (self.cur.kind == "KW" and self.cur.value == "to"):
                raise self._err("expected 'to' in move")
            self.pos += 1
            s = Move(item, self._ident("a room name"))
        elif word == "give":
            s = Give(self._ident("an item name"))
        elif word == "score":
            s = Score(self._expr())
        elif word == "end":
            if not (self.cur.kind == "KW" and self.cur.value in ("win", "lose")):
                raise self._err("expected 'win' or 'lose' after end")
            s = End(str(self.cur.value))
            self.pos += 1
        elif word == "if":
            return self._if()
        else:
            raise ParseError(f"'{word}' cannot start a statement", t.line, t.col)
        self._eol()
        return s

    def _if(self) -> If:
        cond = self._expr()
        if self.cur.kind != "COLON":
            raise self._err("expected ':' after if condition")
        self.pos += 1
        then = self.block()
        orelse: tuple[Stmt, ...] = ()
        if self.cur.kind == "KW" and self.cur.value == "else":
            self.pos += 1
            if self.cur.kind != "COLON":
                raise self._err("expected ':' after else")
            self.pos += 1
            orelse = self.block()
        return If(cond, then, orelse)


def parse_statements(source: str) -> tuple[Stmt, ...]:
    """Parse a flat sequence of top-level statements."""
    p = StmtParser(tokenize(source))
    out: list[Stmt] = []
    while p.cur.kind != "EOF":
        out.append(p.statement())
    return tuple(out)


def dump(stmts: tuple[Stmt, ...], depth: int = 0) -> str:
    """Readable multi-line dump of a statement tree (used by tests and tooling)."""
    from .scriptexpr import to_sexpr
    pad, lines = "  " * depth, []
    for s in stmts:
        if isinstance(s, Say):
            lines.append(f"{pad}say {to_sexpr(s.expr)}")
        elif isinstance(s, Set):
            lines.append(f"{pad}set {s.name} {to_sexpr(s.expr)}")
        elif isinstance(s, Inc):
            lines.append(f"{pad}{'inc' if s.delta > 0 else 'dec'} {s.name}")
        elif isinstance(s, Move):
            lines.append(f"{pad}move {s.item} -> {s.room}")
        elif isinstance(s, Give):
            lines.append(f"{pad}give {s.item}")
        elif isinstance(s, Score):
            lines.append(f"{pad}score {to_sexpr(s.expr)}")
        elif isinstance(s, End):
            lines.append(f"{pad}end {s.outcome}")
        else:
            lines.append(f"{pad}if {to_sexpr(s.cond)}")
            lines.append(dump(s.then, depth + 1))
            if s.orelse:
                lines.append(f"{pad}else")
                lines.append(dump(s.orelse, depth + 1))
    return "\n".join(lines)
