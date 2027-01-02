"""Statement parser, part 3 (task 4.4): UPDATE ... SET ... [WHERE] and DELETE FROM ... [WHERE]."""
from __future__ import annotations

from . import ast as A
from .lexer import tokenize
from .parser import Parser
from .stream import ParseError
from .tokens import TokenType


def _assignment(p: Parser) -> A.Assignment:
    ts = p.ts
    column = ts.expect_ident().value
    t = ts.peek()
    if not (t.type is TokenType.OP and t.value == "="):
        raise ParseError(f"expected '=' after column {column!r}, found {ts._desc()}", t)
    ts.next()
    return A.Assignment(column, p.parse_expression())


def parse_update_from(p: Parser) -> A.Update:
    """Parse an UPDATE statement starting at the UPDATE keyword."""
    ts = p.ts
    ts.expect_kw("UPDATE")
    table = ts.expect_ident().value
    ts.expect_kw("SET")
    assignments = [_assignment(p)]
    while ts.match_punct(","):
        assignments.append(_assignment(p))
    seen: set[str] = set()
    for a in assignments:
        key = a.column.lower()
        if key in seen:
            raise ParseError(f"column {a.column!r} assigned more than once", ts.peek())
        seen.add(key)
    where = p.parse_expression() if ts.match_kw("WHERE") else None
    return A.Update(table, tuple(assignments), where)


def parse_delete_from(p: Parser) -> A.Delete:
    """Parse a DELETE statement starting at the DELETE keyword."""
    ts = p.ts
    ts.expect_kw("DELETE")
    ts.expect_kw("FROM")
    table = ts.expect_ident().value
    where = p.parse_expression() if ts.match_kw("WHERE") else None
    return A.Delete(table, where)


def _finish(p: Parser, node):
    p.ts.match_punct(";")
    if not p.ts.at_end():
        raise ParseError(f"unexpected {p.ts._desc()} after statement", p.ts.peek())
    return node


def parse_update(src: str) -> A.Update:
    """Parse one complete UPDATE statement (optional trailing semicolon)."""
    p = Parser(tokenize(src))
    return _finish(p, parse_update_from(p))


def parse_delete(src: str) -> A.Delete:
    """Parse one complete DELETE statement (optional trailing semicolon)."""
    p = Parser(tokenize(src))
    return _finish(p, parse_delete_from(p))
