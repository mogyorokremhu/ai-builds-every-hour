"""AST nodes for MiniDB: expressions (2.1), DML statements (2.2) and DDL statements (2.3)."""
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


# ---- DDL ------------------------------------------------------------------
@dataclass(frozen=True)
class ColumnDef(Node):
    """One column in CREATE TABLE: name, type name and constraints."""
    name: str
    type_name: str = "TEXT"
    primary_key: bool = False
    not_null: bool = False
    unique: bool = False
    default: Optional[Node] = None


@dataclass(frozen=True)
class CreateTable(Node):
    name: str = ""
    columns: tuple = ()
    if_not_exists: bool = False

    def column_names(self) -> tuple:
        return tuple(c.name for c in self.columns)

    def primary_key(self) -> Optional[str]:
        for c in self.columns:
            if c.primary_key:
                return c.name
        return None


@dataclass(frozen=True)
class DropTable(Node):
    name: str = ""
    if_exists: bool = False


@dataclass(frozen=True)
class CreateIndex(Node):
    name: str = ""
    table: str = ""
    columns: tuple = ()
    unique: bool = False
    if_not_exists: bool = False


@dataclass(frozen=True)
class DropIndex(Node):
    name: str = ""
    if_exists: bool = False


EXPRESSION_NODES = (Literal, Column, Star, UnaryOp, BinaryOp, FunctionCall, IsNull, Between, InList, Case)
DDL_NODES = (CreateTable, DropTable, CreateIndex, DropIndex)
STATEMENT_NODES = (Select, Insert, Update, Delete) + DDL_NODES


def is_expression(node: object) -> bool:
    return isinstance(node, EXPRESSION_NODES)


def is_statement(node: object) -> bool:
    return isinstance(node, STATEMENT_NODES)


def is_ddl(node: object) -> bool:
    return isinstance(node, DDL_NODES)
