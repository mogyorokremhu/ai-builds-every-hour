"""Expression parser for the Advent scripting language (task 11.3).

Precedence-climbing parser over the token list from ``scriptlexer.tokenize``.
Produces a small AST; operator precedences come from ``script_spec``.
"""
from __future__ import annotations

from dataclasses import dataclass

from .scriptlexer import Token
from .script_spec import BINARY_OPS, BUILTINS, UNARY_OPS


class ParseError(Exception):
    """A syntax error with a source position."""

    def __init__(self, message: str, line: int, col: int) -> None:
        super().__init__(f"{line}:{col}: {message}")
        self.message, self.line, self.col = message, line, col


@dataclass(frozen=True)
class Num:
    value: int


@dataclass(frozen=True)
class Str:
    value: str


@dataclass(frozen=True)
class Bool:
    value: bool


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Unary:
    op: str
    operand: "Expr"


@dataclass(frozen=True)
class Binary:
    op: str
    left: "Expr"
    right: "Expr"


@dataclass(frozen=True)
class Call:
    """A builtin call such as ``has lamp`` or ``random 6``."""
    name: str
    arg: "Expr"


Expr = Num | Str | Bool | Var | Unary | Binary | Call

_ARG_KINDS = ("NUM", "STR", "IDENT", "LPAREN")


class ExprParser:
    """Parses one expression starting at ``pos`` in a token list."""

    def __init__(self, tokens: list[Token], pos: int = 0) -> None:
        self.toks, self.pos = tokens, pos

    @property
    def cur(self) -> Token:
        return self.toks[self.pos]

    def _err(self, msg: str, tok: Token | None = None) -> ParseError:
        t = tok or self.cur
        return ParseError(msg, t.line, t.col)

    def _op(self) -> str | None:
        t = self.cur
        if t.kind == "OP" and t.value in BINARY_OPS:
            return str(t.value)
        if t.kind == "KW" and t.value in ("and", "or"):
            return str(t.value)
        return None

    def parse(self, min_prec: int = 1) -> Expr:
        left = self._unary()
        while True:
            op = self._op()
            if op is None or BINARY_OPS[op] < min_prec:
                return left
            self.pos += 1
            right = self.parse(BINARY_OPS[op] + 1)
            left = Binary(op, left, right)

    def _unary(self) -> Expr:
        t = self.cur
        if (t.kind == "KW" and t.value == "not") or (t.kind == "OP" and t.value == "-"):
            self.pos += 1
            op = str(t.value)
            # 'not' binds looser than comparison, '-' binds tightest.
            operand = self.parse(UNARY_OPS[op]) if op == "not" else self._unary()
            return Unary(op, operand)
        return self._primary()

    def _primary(self) -> Expr:
        t = self.cur
        if t.kind == "NUM":
            self.pos += 1
            return Num(int(t.value))  # type: ignore[arg-type]
        if t.kind == "STR":
            self.pos += 1
            return Str(str(t.value))
        if t.kind == "IDENT":
            self.pos += 1
            return Var(str(t.value))
        if t.kind == "KW" and t.value in ("true", "false"):
            self.pos += 1
            return Bool(t.value == "true")
        if t.kind == "KW" and t.value in BUILTINS:
            self.pos += 1
            if self.cur.kind not in _ARG_KINDS:
                raise self._err(f"'{t.value}' needs an argument")
            return Call(str(t.value), self._primary())
        if t.kind == "LPAREN":
            self.pos += 1
            inner = self.parse()
            if self.cur.kind != "RPAREN":
                raise self._err("expected ')'")
            self.pos += 1
            return inner
        if t.kind in ("NEWLINE", "EOF"):
            raise self._err("expected an expression")
        raise self._err(f"unexpected {t.value!r} in expression")


def parse_expression(tokens: list[Token], pos: int = 0) -> tuple[Expr, int]:
    """Parse an expression; return (ast, index of the first unconsumed token)."""
    p = ExprParser(tokens, pos)
    e = p.parse()
    return e, p.pos


def parse_source(source: str) -> Expr:
    """Tokenize and parse a complete one-line expression."""
    from .scriptlexer import tokenize
    toks = tokenize(source)
    e, pos = parse_expression(toks)
    if toks[pos].kind != "NEWLINE":
        raise ParseError(f"unexpected {toks[pos].value!r} after expression", toks[pos].line, toks[pos].col)
    return e


def to_sexpr(e: Expr) -> str:
    """Render an AST as a compact s-expression (handy in tests and error output)."""
    if isinstance(e, Num):
        return str(e.value)
    if isinstance(e, Str):
        return repr(e.value)
    if isinstance(e, Bool):
        return "true" if e.value else "false"
    if isinstance(e, Var):
        return e.name
    if isinstance(e, Unary):
        return f"({e.op} {to_sexpr(e.operand)})"
    if isinstance(e, Call):
        return f"({e.name} {to_sexpr(e.arg)})"
    return f"({e.op} {to_sexpr(e.left)} {to_sexpr(e.right)})"
