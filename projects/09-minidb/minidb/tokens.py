"""Token types and the keyword table."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    KEYWORD = auto()
    IDENT = auto()
    INTEGER = auto()
    REAL = auto()
    STRING = auto()
    OP = auto()
    PUNCT = auto()
    EOF = auto()


KEYWORDS = frozenset("""
SELECT FROM WHERE INSERT INTO VALUES UPDATE SET DELETE CREATE DROP TABLE INDEX ON UNIQUE PRIMARY KEY
NOT NULL DEFAULT AND OR IS IN LIKE BETWEEN AS ORDER BY GROUP HAVING LIMIT OFFSET ASC DESC DISTINCT
JOIN INNER LEFT OUTER CROSS BEGIN COMMIT ROLLBACK TRUE FALSE CASE WHEN THEN ELSE END
INTEGER REAL TEXT BOOLEAN
""".split())

OPERATORS = ("<=", ">=", "<>", "!=", "||", "=", "<", ">", "+", "-", "*", "/", "%")
PUNCTUATION = "(),;."


@dataclass(frozen=True)
class Token:
    """A lexical token. Keywords are stored upper-cased in `value`."""
    type: TokenType
    value: str
    line: int
    col: int

    def is_kw(self, *names: str) -> bool:
        return self.type is TokenType.KEYWORD and self.value in names
