"""Statement parser, part 5 (task 4.6): DROP TABLE, CREATE [UNIQUE] INDEX and DROP INDEX."""
from __future__ import annotations

from . import ast as A
from .create_table_parser import _match_word
from .lexer import tokenize
from .parser import Parser
from .stream import ParseError


def _if_exists(p: Parser) -> bool:
    if _match_word(p, "IF"):
        if not _match_word(p, "EXISTS"):
            raise ParseError(f"expected EXISTS, found {p.ts._desc()}", p.ts.peek())
        return True
    return False


def parse_drop_table_from(p: Parser) -> A.DropTable:
    """Parse DROP TABLE [IF EXISTS] name."""
    ts = p.ts
    ts.expect_kw("DROP")
    ts.expect_kw("TABLE")
    if_exists = _if_exists(p)
    return A.DropTable(ts.expect_ident().value, if_exists)


def parse_drop_index_from(p: Parser) -> A.DropIndex:
    """Parse DROP INDEX [IF EXISTS] name."""
    ts = p.ts
    ts.expect_kw("DROP")
    ts.expect_kw("INDEX")
    if_exists = _if_exists(p)
    return A.DropIndex(ts.expect_ident().value, if_exists)


def parse_create_index_from(p: Parser) -> A.CreateIndex:
    """Parse CREATE [UNIQUE] INDEX [IF NOT EXISTS] name ON table (col, ...)."""
    ts = p.ts
    ts.expect_kw("CREATE")
    unique = ts.match_kw("UNIQUE") is not None
    ts.expect_kw("INDEX")
    if_not_exists = False
    if _match_word(p, "IF"):
        ts.expect_kw("NOT")
        if not _match_word(p, "EXISTS"):
            raise ParseError(f"expected EXISTS, found {ts._desc()}", ts.peek())
        if_not_exists = True
    name = ts.expect_ident().value
    ts.expect_kw("ON")
    table = ts.expect_ident().value
    ts.expect_punct("(")
    cols = [ts.expect_ident().value]
    while ts.match_punct(","):
        cols.append(ts.expect_ident().value)
    ts.expect_punct(")")
    lowered = [c.lower() for c in cols]
    if len(set(lowered)) != len(lowered):
        raise ParseError("duplicate column in index", ts.peek())
    return A.CreateIndex(name, table, tuple(cols), unique, if_not_exists)


def _finish(p: Parser, node):
    p.ts.match_punct(";")
    if not p.ts.at_end():
        raise ParseError(f"unexpected {p.ts._desc()} after statement", p.ts.peek())
    return node


def parse_drop_table(src: str) -> A.DropTable:
    p = Parser(tokenize(src))
    return _finish(p, parse_drop_table_from(p))


def parse_drop_index(src: str) -> A.DropIndex:
    p = Parser(tokenize(src))
    return _finish(p, parse_drop_index_from(p))


def parse_create_index(src: str) -> A.CreateIndex:
    p = Parser(tokenize(src))
    return _finish(p, parse_create_index_from(p))
