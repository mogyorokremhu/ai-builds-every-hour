"""Statement parser, part 4 (task 4.5): CREATE TABLE with column constraints."""
from __future__ import annotations

from . import ast as A
from .lexer import tokenize
from .parser import Parser
from .stream import ParseError
from .tokens import TokenType

TYPE_NAMES = ("INTEGER", "REAL", "TEXT", "BOOLEAN")


def _match_word(p: Parser, word: str) -> bool:
    """Match a non-keyword word (IF, EXISTS) case-insensitively."""
    t = p.ts.peek()
    if t.type is TokenType.IDENT and str(t.value).upper() == word:
        p.ts.next()
        return True
    return False


def _column_def(p: Parser) -> A.ColumnDef:
    ts = p.ts
    name = ts.expect_ident().value
    type_name = ts.expect_kw(*TYPE_NAMES).value.upper()
    flags = {"primary_key": False, "not_null": False, "unique": False}
    default = None
    has_default = False
    while True:
        if ts.match_kw("PRIMARY"):
            ts.expect_kw("KEY")
            if flags["primary_key"]:
                raise ParseError(f"duplicate PRIMARY KEY on column {name!r}", ts.peek())
            flags["primary_key"] = True
        elif ts.match_kw("NOT"):
            ts.expect_kw("NULL")
            flags["not_null"] = True
        elif ts.match_kw("UNIQUE"):
            flags["unique"] = True
        elif ts.match_kw("DEFAULT"):
            if has_default:
                raise ParseError(f"duplicate DEFAULT on column {name!r}", ts.peek())
            default = p.parse_expression()
            has_default = True
        else:
            break
    return A.ColumnDef(name, type_name, default=default, **flags)


def parse_create_table_from(p: Parser) -> A.CreateTable:
    """Parse CREATE TABLE [IF NOT EXISTS] name (col type constraints, ...)."""
    ts = p.ts
    ts.expect_kw("CREATE")
    ts.expect_kw("TABLE")
    if_not_exists = False
    if _match_word(p, "IF"):
        ts.expect_kw("NOT")
        if not _match_word(p, "EXISTS"):
            raise ParseError(f"expected EXISTS, found {ts._desc()}", ts.peek())
        if_not_exists = True
    name = ts.expect_ident().value
    ts.expect_punct("(")
    cols = [_column_def(p)]
    while ts.match_punct(","):
        cols.append(_column_def(p))
    ts.expect_punct(")")
    seen: set[str] = set()
    for c in cols:
        if c.name.lower() in seen:
            raise ParseError(f"duplicate column name {c.name!r}", ts.peek())
        seen.add(c.name.lower())
    if sum(c.primary_key for c in cols) > 1:
        raise ParseError("table has more than one PRIMARY KEY", ts.peek())
    return A.CreateTable(name, tuple(cols), if_not_exists)


def parse_create_table(src: str) -> A.CreateTable:
    """Parse one complete CREATE TABLE statement (optional trailing semicolon)."""
    p = Parser(tokenize(src))
    node = parse_create_table_from(p)
    p.ts.match_punct(";")
    if not p.ts.at_end():
        raise ParseError(f"unexpected {p.ts._desc()} after statement", p.ts.peek())
    return node
