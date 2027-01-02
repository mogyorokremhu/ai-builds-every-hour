"""Statement parser, part 1 (task 4.1): SELECT [DISTINCT] list FROM table [alias] [WHERE expr]."""
from __future__ import annotations

from . import ast as A
from .lexer import tokenize
from .parser import Parser
from .stream import ParseError
from .tokens import TokenType


def _is_star(p: Parser) -> bool:
    t = p.ts.peek()
    return t.type is TokenType.OP and t.value == "*"


def _select_item(p: Parser) -> A.SelectItem:
    ts = p.ts
    if _is_star(p):
        ts.next()
        return A.SelectItem(A.Star())
    # table.* form
    if (ts.peek().type is TokenType.IDENT and ts.peek(1).type is TokenType.PUNCT
            and ts.peek(1).value == "." and ts.peek(2).type is TokenType.OP
            and ts.peek(2).value == "*"):
        tbl = ts.next().value
        ts.next(); ts.next()
        return A.SelectItem(A.Star(tbl))
    expr = p.parse_expression()
    alias = None
    if ts.match_kw("AS"):
        alias = ts.expect_ident().value
    elif ts.peek().type is TokenType.IDENT:
        alias = ts.next().value
    return A.SelectItem(expr, alias)


def parse_select_from(p: Parser) -> A.Select:
    """Parse a SELECT statement starting at the SELECT keyword (no trailing clauses yet)."""
    ts = p.ts
    ts.expect_kw("SELECT")
    distinct = ts.match_kw("DISTINCT") is not None
    items = [_select_item(p)]
    while ts.match_punct(","):
        items.append(_select_item(p))
    table = None
    if ts.match_kw("FROM"):
        name = ts.expect_ident().value
        alias = None
        if ts.match_kw("AS"):
            alias = ts.expect_ident().value
        elif ts.peek().type is TokenType.IDENT:
            alias = ts.next().value
        table = A.TableRef(name, alias)
    where = p.parse_expression() if ts.match_kw("WHERE") else None
    if where is not None and table is None:
        raise ParseError("WHERE requires a FROM clause", ts.peek())
    return A.Select(tuple(items), table, where, (), None, None, distinct)


def parse_select(src: str) -> A.Select:
    """Parse one complete SELECT statement (optional trailing semicolon)."""
    p = Parser(tokenize(src))
    node = parse_select_from(p)
    ts = p.ts
    ts.match_punct(";")
    if not ts.at_end():
        raise ParseError(f"unexpected {ts._desc()} after statement", ts.peek())
    return node
