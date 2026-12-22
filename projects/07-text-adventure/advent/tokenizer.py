"""Tokenizer: turn a raw input line into lowercase word tokens and quoted strings."""
from __future__ import annotations

from dataclasses import dataclass

_PUNCT = ".,;:!?()[]{}"


@dataclass(frozen=True)
class Token:
    """One lexical unit: a plain word or a quoted string."""

    text: str
    quoted: bool = False


def tokenize(line: str) -> list[Token]:
    """Split a line into tokens.

    - words are lowercased and stripped of surrounding punctuation
    - "double" or 'single' quoted spans become ONE token (quoted=True, case kept)
    - a lone apostrophe inside a word (e.g. "lamp's") is kept
    - unterminated quotes run to the end of the line
    """
    tokens: list[Token] = []
    i, n = 0, len(line)
    while i < n:
        ch = line[i]
        if ch.isspace():
            i += 1
        elif ch == '"' or (ch == "'" and _opens_quote(line, i)):
            end = line.find(ch, i + 1)
            if end == -1:
                end = n
            text = line[i + 1:end]
            if text:
                tokens.append(Token(text, True))
            i = end + 1
        else:
            j = i
            while j < n and not line[j].isspace() and line[j] != '"':
                j += 1
            word = line[i:j].strip(_PUNCT).lower()
            if word:
                tokens.append(Token(word))
            i = j
    return tokens


def _opens_quote(line: str, i: int) -> bool:
    """A single quote opens a string only at the start of a word and with a closer later."""
    at_word_start = i == 0 or line[i - 1].isspace()
    return at_word_start and line.find("'", i + 1) != -1


def words(line: str) -> list[str]:
    """Convenience: just the token texts."""
    return [t.text for t in tokenize(line)]
