"""Pretty-printer: turn AST nodes back into SQL text (task 2.4)."""
from __future__ import annotations

from . import ast as A

_PREC = {"OR": 1, "AND": 2, "=": 4, "<>": 4, "<": 4, "<=": 4, ">": 4, ">=": 4, "LIKE": 4,
         "||": 5, "+": 6, "-": 6, "*": 7, "/": 7, "%": 7}


def quote_ident(name: str) -> str:
    """Quote an identifier only when it is not a plain word."""
    if name and (name[0].isalpha() or name[0] == "_") and all(c.isalnum() or c == "_" for c in name):
        return name
    return '"' + name.replace('"', '""') + '"'


def _lit(v) -> str:
    if v is None:
        return "NULL"
    if v is True:
        return "TRUE"
    if v is False:
        return "FALSE"
    if isinstance(v, str):
        return "'" + v.replace("'", "''") + "'"
    return repr(v)


def _prec(node) -> int:
    if isinstance(node, A.BinaryOp):
        return _PREC.get(node.op, 4)
    if isinstance(node, (A.IsNull, A.Between, A.InList)):
        return 4
    if isinstance(node, A.UnaryOp) and node.op == "NOT":
        return 3
    return 10


def expr_sql(node: A.Node, parent: int = 0) -> str:
    """Render an expression, adding parentheses only where precedence needs them."""
    s = _expr(node)
    return f"({s})" if _prec(node) < parent else s


def _expr(n: A.Node) -> str:
    if isinstance(n, A.Literal):
        return _lit(n.value)
    if isinstance(n, A.Column):
        return (quote_ident(n.table) + "." if n.table else "") + quote_ident(n.name)
    if isinstance(n, A.Star):
        return (quote_ident(n.table) + "." if n.table else "") + "*"
    if isinstance(n, A.UnaryOp):
        if n.op == "NOT":
            return "NOT " + expr_sql(n.operand, 3)
        return n.op + expr_sql(n.operand, 9)
    if isinstance(n, A.BinaryOp):
        p = _PREC.get(n.op, 4)
        return f"{expr_sql(n.left, p)} {n.op} {expr_sql(n.right, p + 1)}"
    if isinstance(n, A.FunctionCall):
        args = ", ".join(expr_sql(a) for a in n.args)
        return f"{n.name.upper()}({'DISTINCT ' if n.distinct else ''}{args})"
    if isinstance(n, A.IsNull):
        return f"{expr_sql(n.operand, 5)} IS {'NOT ' if n.negated else ''}NULL"
    if isinstance(n, A.Between):
        return (f"{expr_sql(n.operand, 5)} {'NOT ' if n.negated else ''}BETWEEN "
                f"{expr_sql(n.low, 5)} AND {expr_sql(n.high, 5)}")
    if isinstance(n, A.InList):
        return (f"{expr_sql(n.operand, 5)} {'NOT ' if n.negated else ''}IN ("
                + ", ".join(expr_sql(i) for i in n.items) + ")")
    if isinstance(n, A.Case):
        parts = ["CASE"] + [f"WHEN {expr_sql(c)} THEN {expr_sql(v)}" for c, v in n.whens]
        if n.else_ is not None:
            parts.append("ELSE " + expr_sql(n.else_))
        return " ".join(parts + ["END"])
    raise TypeError(f"cannot print expression {type(n).__name__}")


def _column_def(c: A.ColumnDef) -> str:
    s = f"{quote_ident(c.name)} {c.type_name}"
    if c.primary_key:
        s += " PRIMARY KEY"
    if c.not_null:
        s += " NOT NULL"
    if c.unique:
        s += " UNIQUE"
    if c.default is not None:
        s += " DEFAULT " + expr_sql(c.default)
    return s


def to_sql(node: A.Node) -> str:
    """Render any statement or expression node as SQL (statements end with `;`)."""
    if isinstance(node, A.Select):
        items = ", ".join(expr_sql(i.expr) + (f" AS {quote_ident(i.alias)}" if i.alias else "")
                          for i in node.items)
        s = "SELECT " + ("DISTINCT " if node.distinct else "") + items
        if node.table:
            s += " FROM " + quote_ident(node.table.name)
            if node.table.alias:
                s += " AS " + quote_ident(node.table.alias)
        if node.where is not None:
            s += " WHERE " + expr_sql(node.where)
        if node.order_by:
            s += " ORDER BY " + ", ".join(expr_sql(o.expr) + (" DESC" if o.descending else "")
                                          for o in node.order_by)
        if node.limit is not None:
            s += f" LIMIT {node.limit}"
        if node.offset is not None:
            s += f" OFFSET {node.offset}"
        return s + ";"
    if isinstance(node, A.Insert):
        cols = " (" + ", ".join(quote_ident(c) for c in node.columns) + ")" if node.columns else ""
        rows = ", ".join("(" + ", ".join(expr_sql(v) for v in r) + ")" for r in node.rows)
        return f"INSERT INTO {quote_ident(node.table)}{cols} VALUES {rows};"
    if isinstance(node, A.Update):
        sets = ", ".join(f"{quote_ident(a.column)} = {expr_sql(a.value)}" for a in node.assignments)
        w = f" WHERE {expr_sql(node.where)}" if node.where is not None else ""
        return f"UPDATE {quote_ident(node.table)} SET {sets}{w};"
    if isinstance(node, A.Delete):
        w = f" WHERE {expr_sql(node.where)}" if node.where is not None else ""
        return f"DELETE FROM {quote_ident(node.table)}{w};"
    if isinstance(node, A.CreateTable):
        ine = "IF NOT EXISTS " if node.if_not_exists else ""
        cols = ", ".join(_column_def(c) for c in node.columns)
        return f"CREATE TABLE {ine}{quote_ident(node.name)} ({cols});"
    if isinstance(node, A.DropTable):
        return f"DROP TABLE {'IF EXISTS ' if node.if_exists else ''}{quote_ident(node.name)};"
    if isinstance(node, A.CreateIndex):
        return (f"CREATE {'UNIQUE ' if node.unique else ''}INDEX "
                f"{'IF NOT EXISTS ' if node.if_not_exists else ''}{quote_ident(node.name)} ON "
                f"{quote_ident(node.table)} (" + ", ".join(quote_ident(c) for c in node.columns) + ");")
    if isinstance(node, A.DropIndex):
        return f"DROP INDEX {'IF EXISTS ' if node.if_exists else ''}{quote_ident(node.name)};"
    return expr_sql(node)
