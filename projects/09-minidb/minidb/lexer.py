"""SQL lexer: turns source text into a list of Tokens with line/column positions."""
from __future__ import annotations

from .tokens import KEYWORDS, OPERATORS, PUNCTUATION, Token, TokenType


class LexError(Exception):
    def __init__(self, message: str, line: int, col: int):
        super().__init__(f"{message} at line {line}, column {col}")
        self.message = message
        self.line, self.col = line, col

    def pretty(self, src: str) -> str:
        """Message with the offending source line and a caret under the column."""
        from .errors import format_error
        return format_error(src, self.message, self.line, self.col)


def tokenize(src: str) -> list[Token]:
    """Tokenize `src`; the result always ends with an EOF token."""
    toks: list[Token] = []
    i, line, col, n = 0, 1, 1, len(src)

    def adv(k: int) -> None:
        nonlocal i, line, col
        for ch in src[i:i + k]:
            if ch == "\n":
                line, col = line + 1, 1
            else:
                col += 1
        i += k

    while i < n:
        c = src[i]
        if c.isspace():
            adv(1)
        elif src.startswith("--", i):
            j = src.find("\n", i)
            adv((n if j < 0 else j) - i)
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            if j < 0:
                raise LexError("unterminated comment", line, col)
            adv(j + 2 - i)
        elif c.isalpha() or c == "_":
            j = i
            while j < n and (src[j].isalnum() or src[j] == "_"):
                j += 1
            word = src[i:j]
            up = word.upper()
            if up in KEYWORDS:
                toks.append(Token(TokenType.KEYWORD, up, line, col))
            else:
                toks.append(Token(TokenType.IDENT, word, line, col))
            adv(j - i)
        elif c.isdigit() or (c == "." and i + 1 < n and src[i + 1].isdigit()):
            j, real = i, False
            while j < n and src[j].isdigit():
                j += 1
            if j < n and src[j] == ".":
                real = True
                j += 1
                while j < n and src[j].isdigit():
                    j += 1
            if j < n and src[j] in "eE":
                k = j + 1
                if k < n and src[k] in "+-":
                    k += 1
                if k < n and src[k].isdigit():
                    while k < n and src[k].isdigit():
                        k += 1
                    real, j = True, k
            toks.append(Token(TokenType.REAL if real else TokenType.INTEGER, src[i:j], line, col))
            adv(j - i)
        elif c == "'":
            sl, sc = line, col
            j, buf = i + 1, []
            while True:
                if j >= n:
                    raise LexError("unterminated string", sl, sc)
                if src[j] == "'":
                    if j + 1 < n and src[j + 1] == "'":  # escaped quote
                        buf.append("'")
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            toks.append(Token(TokenType.STRING, "".join(buf), sl, sc))
            adv(j + 1 - i)
        elif c in '"`':
            sl, sc = line, col
            j, buf = i + 1, []
            while True:
                if j >= n:
                    raise LexError("unterminated quoted identifier", sl, sc)
                if src[j] == c:
                    if j + 1 < n and src[j + 1] == c:
                        buf.append(c)
                        j += 2
                        continue
                    break
                buf.append(src[j])
                j += 1
            if not buf:
                raise LexError("empty quoted identifier", sl, sc)
            toks.append(Token(TokenType.IDENT, "".join(buf), sl, sc))
            adv(j + 1 - i)
        else:
            op = next((o for o in OPERATORS if src.startswith(o, i)), None)
            if op:
                toks.append(Token(TokenType.OP, op, line, col))
                adv(len(op))
            elif c in PUNCTUATION:
                toks.append(Token(TokenType.PUNCT, c, line, col))
                adv(1)
            else:
                raise LexError(f"unexpected character {c!r}", line, col)
    toks.append(Token(TokenType.EOF, "", line, col))
    return toks
