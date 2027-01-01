"""AST nodes for MiniDB: expressions (task 2.1) and DML statements (task 2.2)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional, Union


@dataclass(frozen=True)
class Node:
    """Base class for every AST node."""


# ---- expressions ----------------------------------------------------------
@dataclass(frozen=True)
class Literal(Node):
    """A constant: int, float, str, bool or None (NULL)."""
    value: Union[int, float, str, bool, None]


@dataclass(frozen=True)
class Column(Node):
    """A column reference, optionally qualified by a table name."""
    name: str
    table: Optional[str] = None


@dataclass(frozen=True)
class Star(Node):
    """`*` or `table.*` in a select list, or inside COUNT(*)."""
    table: Optional[str] = None


@dataclass(frozen=True)
class UnaryOp(Node):
    op: str  # "-", "+", "NOT"
    operand: Node = None  # type: ignore[assignment]


@dataclass(frozen=True)
class BinaryOp(Node):
    op: str  # + - * / % || = <> < <= > >= AND OR LIKE
    left: Node = None  # type: ignore[assignment]
    right: Node = None  # type: ignore[assignment]


@dataclass(frozen=True)
class FunctionCall(Node):
    name: str
    args: tuple = ()
    distinct: bool = False


@dataclass(frozen=True)
class IsNull(Node):
    operand: Node = None  # type: ignore[assignment]
    negated: bool = False


@dataclass(frozen=True)
class Between(Node):
    operand: Node = None  # type: ignore[assignment]
    low: Node = None  # type: ignore[assignment]
    high: Node = None  # type: ignore[assignment]
    negated: bool = False


@dataclass(frozen=True)
class InList(Node):
    operand: Node = None  # type: ignore[assignment]
    items: tuple = ()
    negated: bool = False


@dataclass(frozen=True)
class Case(Node):
    """CASE WHEN c THEN v ... [ELSE e] END; `whens` is a tuple of (cond, value)."""
    whens: tuple = ()
    else_: Optional[Node] = None


# ---- DML statements -------------------------------------------------------
@dataclass(frozen=True)
class SelectItem(Node):
    expr: Node = None  # type: ignore[assignment]
    alias: Optional[str] = None


@dataclass(frozen=True)
class OrderItem(Node):
    expr: Node = None  # type: ignore[assignment]
    descending: bool = False


@dataclass(frozen=True)
class TableRef(Node):
    name: str = ""
    alias: Optional[str] = None


@dataclass(frozen=True)
class Select(Node):
    items: tuple = ()
    table: Optional[TableRef] = None
    where: Optional[Node] = None
    order_by: tuple = ()
    limit: Optional[int] = None
    offset: Optional[int] = None
    distinct: bool = False


@dataclass(frozen=True)
class Insert(Node):
    table: str = ""
    columns: tuple = ()      # empty tuple = all columns in table order
    rows: tuple = ()         # tuple of tuples of expressions


@dataclass(frozen=True)
class Assignment(Node):
    column: str = ""
    value: Node = None  # type: ignore[assignment]


@dataclass(frozen=True)
class Update(Node):
    table: str = ""
    assignments: tuple = ()
    where: Optional[Node] = None


@dataclass(frozen=True)
class Delete(Node):
    table: str = ""
    where: Optional[Node] = None


EXPRESSION_NODES = (Literal, Column, Star, UnaryOp, BinaryOp, FunctionCall, IsNull, Between, InList, Case)
STATEMENT_NODES = (Select, Insert, Update, Delete)


def is_expression(node: object) -> bool:
    return isinstance(node, EXPRESSION_NODES)


def is_statement(node: object) -> bool:
    return isinstance(node, STATEMENT_NODES)
