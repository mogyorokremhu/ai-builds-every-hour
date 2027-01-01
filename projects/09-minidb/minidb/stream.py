"""TokenStream: peek/next/expect helpers used by the parser."""
from __future__ import annotations

from .tokens import Token, TokenType


class ParseError(Exception):
    def __init__(self, message: str, token: Token):
        super().__init__(f"{message} at line {token.line}, column {token.col}")
        self.message, self.token = message, token


class TokenStream:
    def __init__(self, tokens: list[Token]):
        if not tokens or tokens[-1].type is not TokenType.EOF:
            raise ValueError("token list must end with EOF")
        self.tokens, self.pos = tokens, 0

    def peek(self, k: int = 0) -> Token:
        return self.tokens[min(self.pos + k, len(self.tokens) - 1)]

    def next(self) -> Token:
        t = self.peek()
        if t.type is not TokenType.EOF:
            self.pos += 1
        return t

    def at_end(self) -> bool:
        return self.peek().type is TokenType.EOF

    def match_kw(self, *names: str) -> Token | None:
        """Consume and return the next token if it is one of the keywords."""
        if self.peek().is_kw(*names):
            return self.next()
        return None

    def match_punct(self, ch: str) -> Token | None:
        t = self.peek()
        if t.type is TokenType.PUNCT and t.value == ch:
            return self.next()
        return None

    def expect_kw(self, *names: str) -> Token:
        t = self.match_kw(*names)
        if t is None:
            raise ParseError(f"expected {' or '.join(names)}, found {self._desc()}", self.peek())
        return t

    def expect_punct(self, ch: str) -> Token:
        t = self.match_punct(ch)
        if t is None:
            raise ParseError(f"expected '{ch}', found {self._desc()}", self.peek())
        return t

    def expect_ident(self) -> Token:
        if self.peek().type is not TokenType.IDENT:
            raise ParseError(f"expected identifier, found {self._desc()}", self.peek())
        return self.next()

    def _desc(self) -> str:
        t = self.peek()
        return "end of input" if t.type is TokenType.EOF else repr(t.value)

    def mark(self) -> int:
        return self.pos

    def reset(self, mark: int) -> None:
        self.pos = mark
