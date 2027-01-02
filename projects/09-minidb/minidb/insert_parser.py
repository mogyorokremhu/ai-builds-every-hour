"""Statement parser, part 2 (task 4.3): INSERT INTO t [(cols)] VALUES (...), (...)."""
from __future__ import annotations

from . import ast as A
from .lexer import tokenize
from .parser import Parser
from .stream import ParseError


def _value_row(p: Parser) -> tuple:
    ts = p.ts
    ts.expect_punct("(")
    if ts.peek().value == ")":
        raise ParseError("VALUES row must contain at least one expression", ts.peek())
    row = [p.parse_expression()]
    while ts.match_punct(","):
        row.append(p.parse_expression())
    ts.expect_punct(")")
    return tuple(row)


def parse_insert_from(p: Parser) -> A.Insert:
    """Parse an INSERT statement starting at the INSERT keyword."""
    ts = p.ts
    ts.expect_kw("INSERT")
    ts.expect_kw("INTO")
    table = ts.expect_ident().value
    columns: list[str] = []
    if ts.match_punct("("):
        columns.append(ts.expect_ident().value)
        while ts.match_punct(","):
            columns.append(ts.expect_ident().value)
        ts.expect_punct(")")
        if len(set(c.lower() for c in columns)) != len(columns):
            raise ParseError("duplicate column in INSERT column list", ts.peek())
    ts.expect_kw("VALUES")
    rows = [_value_row(p)]
    while ts.match_punct(","):
        rows.append(_value_row(p))
    width = len(rows[0])
    for i, r in enumerate(rows):
        if len(r) != width:
            raise ParseError(f"VALUES row {i + 1} has {len(r)} values, expected {width}", ts.peek())
    if columns and len(columns) != width:
        raise ParseError(f"{len(columns)} columns but {width} values per row", ts.peek())
    return A.Insert(table, tuple(columns), tuple(rows))


def parse_insert(src: str) -> A.Insert:
    """Parse one complete INSERT statement (optional trailing semicolon)."""
    p = Parser(tokenize(src))
    node = parse_insert_from(p)
    p.ts.match_punct(";")
    if not p.ts.at_end():
        raise ParseError(f"unexpected {p.ts._desc()} after statement", p.ts.peek())
    return node
