"""Pratt (precedence-climbing) expression parser.

3.1 provides the skeleton: a binding-power table, atoms (literals and possibly qualified
columns) and the left-associative infix loop for + - * /.  Later tasks extend `INFIX`
and `Parser._prefix` with more operators and forms.
"""
from __future__ import annotations

from . import ast as A
from .lexer import tokenize
from .stream import ParseError, TokenStream
from .tokens import Token, TokenType

# (left binding power, right binding power); higher binds tighter. Left-assoc: right = left + 1.
# Levels are spaced by 10 so later tasks can slot in operators (comparison, NOT, AND, OR...).
PRECEDENCE: dict[str, int] = {
    "OR": 10, "AND": 20, "NOT": 30,
    "=": 40, "<>": 40, "!=": 40, "<": 40, "<=": 40, ">": 40, ">=": 40,
    "||": 50, "+": 60, "-": 60, "*": 70, "/": 70, "%": 70,
}

# Infix operators the parser currently understands (grows in 3.2-3.4).
INFIX: frozenset[str] = frozenset(
    {"+", "-", "*", "/", "%", "||", "=", "<>", "!=", "<", "<=", ">", ">="}
)

# Unary +/- bind tighter than every binary arithmetic operator.
UNARY_BP = 80

# `!=` is accepted as a synonym and normalised to the canonical `<>`.
OP_ALIASES = {"!=": "<>"}


def binding_power(op: str) -> tuple[int, int]:
    """Return (left, right) binding power of a binary operator."""
    lbp = PRECEDENCE[op]
    return lbp, lbp + 1


class Parser:
    def __init__(self, tokens: list[Token]):
        self.ts = TokenStream(tokens)

    def parse_expression(self, min_bp: int = 0) -> A.Node:
        left = self._prefix()
        while True:
            t = self.ts.peek()
            if t.is_kw("AND", "OR"):
                lbp, rbp = binding_power(t.value)
                if lbp < min_bp:
                    break
                self.ts.next()
                left = A.BinaryOp(t.value, left, self.parse_expression(rbp))
                continue
            if PRECEDENCE["="] >= min_bp and self._at_predicate():
                left = self._predicate(left)
                continue
            if t.type is not TokenType.OP or t.value not in INFIX:
                break
            lbp, rbp = binding_power(t.value)
            if lbp < min_bp:
                break
            self.ts.next()
            right = self.parse_expression(rbp)
            left = A.BinaryOp(OP_ALIASES.get(t.value, t.value), left, right)
        return left

    def _at_predicate(self) -> bool:
        t = self.ts.peek()
        if t.is_kw("IS", "BETWEEN", "IN", "LIKE"):
            return True
        return t.is_kw("NOT") and self.ts.peek(1).is_kw("BETWEEN", "IN", "LIKE")

    def _predicate(self, left: A.Node) -> A.Node:
        """Postfix predicates at comparison level: IS [NOT] NULL, [NOT] BETWEEN/IN/LIKE."""
        cmp_rbp = PRECEDENCE["="] + 1
        if self.ts.match_kw("IS"):
            negated = self.ts.match_kw("NOT") is not None
            self.ts.expect_kw("NULL")
            return A.IsNull(left, negated)
        negated = self.ts.match_kw("NOT") is not None
        kw = self.ts.expect_kw("BETWEEN", "IN", "LIKE").value
        if kw == "BETWEEN":
            low = self.parse_expression(cmp_rbp)
            self.ts.expect_kw("AND")
            high = self.parse_expression(cmp_rbp)
            return A.Between(left, low, high, negated)
        if kw == "IN":
            self.ts.expect_punct("(")
            items = [self.parse_expression()]
            while self.ts.match_punct(","):
                items.append(self.parse_expression())
            self.ts.expect_punct(")")
            return A.InList(left, tuple(items), negated)
        node = A.BinaryOp("LIKE", left, self.parse_expression(cmp_rbp))
        return A.UnaryOp("NOT", node) if negated else node

    def _prefix(self) -> A.Node:
        t = self.ts.next()
        if t.type is TokenType.OP and t.value in ("-", "+"):
            operand = self.parse_expression(UNARY_BP)
            if t.value == "-" and isinstance(operand, A.Literal) and type(operand.value) in (int, float):
                return A.Literal(-operand.value)  # fold "-5" into a literal
            return A.UnaryOp(t.value, operand)
        if t.type is TokenType.PUNCT and t.value == "(":
            inner = self.parse_expression()
            close = self.ts.peek()
            if not (close.type is TokenType.PUNCT and close.value == ")"):
                raise ParseError(f"expected ')' to close '(' opened at line {t.line}, column {t.col}", close)
            self.ts.next()
            return inner
        if t.is_kw("NOT"):
            # NOT binds looser than comparison but tighter than AND: NOT a = b -> NOT (a = b)
            return A.UnaryOp("NOT", self.parse_expression(PRECEDENCE["NOT"]))
        if t.type is TokenType.INTEGER:
            return A.Literal(int(t.value))
        if t.type is TokenType.REAL:
            return A.Literal(float(t.value))
        if t.type is TokenType.STRING:
            return A.Literal(t.value)
        if t.is_kw("TRUE"):
            return A.Literal(True)
        if t.is_kw("FALSE"):
            return A.Literal(False)
        if t.is_kw("NULL"):
            return A.Literal(None)
        if t.is_kw("CASE"):
            return self._case()
        if t.type is TokenType.IDENT and self.ts.peek().type is TokenType.PUNCT and self.ts.peek().value == "(":
            return self._call(t.value)
        if t.type is TokenType.IDENT:
            if self.ts.match_punct("."):
                return A.Column(self.ts.expect_ident().value, t.value)
            return A.Column(t.value)
        desc = "end of input" if t.type is TokenType.EOF else repr(t.value)
        raise ParseError(f"expected an expression, found {desc}", t)


def _call(self, name: str) -> A.Node:
    """name(args) | name(*) | name(DISTINCT expr) | name()."""
    self.ts.expect_punct("(")
    if self.ts.match_punct(")"):
        return A.FunctionCall(name, ())
    distinct = self.ts.match_kw("DISTINCT") is not None
    if self.ts.peek().type is TokenType.OP and self.ts.peek().value == "*":
        self.ts.next()
        self.ts.expect_punct(")")
        return A.FunctionCall(name, (A.Star(),), distinct)
    args = [self.parse_expression()]
    while self.ts.match_punct(","):
        args.append(self.parse_expression())
    self.ts.expect_punct(")")
    return A.FunctionCall(name, tuple(args), distinct)


def _case(self) -> A.Node:
    """CASE WHEN c THEN v [WHEN ...] [ELSE e] END, plus simple form CASE x WHEN v THEN ..."""
    subject = None
    if not self.ts.peek().is_kw("WHEN"):
        subject = self.parse_expression()
    whens = []
    while self.ts.match_kw("WHEN"):
        cond = self.parse_expression()
        if subject is not None:
            cond = A.BinaryOp("=", subject, cond)
        self.ts.expect_kw("THEN")
        whens.append((cond, self.parse_expression()))
    if not whens:
        raise ParseError("CASE needs at least one WHEN", self.ts.peek())
    else_ = self.parse_expression() if self.ts.match_kw("ELSE") else None
    self.ts.expect_kw("END")
    return A.Case(tuple(whens), else_)


Parser._call = _call  # type: ignore[attr-defined]
Parser._case = _case  # type: ignore[attr-defined]


def parse_expression(src: str) -> A.Node:
    """Parse `src` as one complete expression."""
    p = Parser(tokenize(src))
    node = p.parse_expression()
    if not p.ts.at_end():
        t = p.ts.peek()
        if t.type is TokenType.PUNCT and t.value == ")":
            raise ParseError("unmatched ')'", t)
        raise ParseError(f"unexpected {p.ts._desc()} after expression", t)
    return node


def parse_expression_pretty(src: str) -> A.Node:
    """Like parse_expression, but errors become ValueError with a source line and caret."""
    from .errors import format_error

    try:
        return parse_expression(src)
    except ParseError as e:
        raise ValueError(format_error(src, e.message, e.token.line, e.token.col)) from None
