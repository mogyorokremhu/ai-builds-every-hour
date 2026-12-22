"""Verb-noun parser: turn a typed line into a Command (verb, noun phrase, preposition, indirect)."""
from __future__ import annotations

from dataclasses import dataclass

from .stopwords import PROTECTED, strip_stopwords
from .tokenizer import Token, tokenize


class ParseError(ValueError):
    """Raised when a line cannot be turned into a Command."""


@dataclass(frozen=True)
class Command:
    """A parsed player command.

    'put the red key in the box' -> verb='put', noun='red key', prep='in', indirect='box'.
    Quoted text ('say "hello"') is kept verbatim in `noun`/`indirect` with its case.
    """

    verb: str
    noun: str = ""
    prep: str = ""
    indirect: str = ""
    raw: str = ""

    @property
    def has_noun(self) -> bool:
        return bool(self.noun)

    @property
    def has_indirect(self) -> bool:
        return bool(self.indirect)


def _phrase(tokens: list[Token]) -> str:
    return " ".join(t.text for t in tokens)


def parse(line: str) -> Command:
    """Parse one input line.

    The first word is the verb. The remaining words form the noun phrase up to the
    first preposition (in/on/into/onto/from/under/with); everything after that
    preposition is the indirect phrase. Raises ParseError on an empty line.
    """
    tokens = strip_stopwords(tokenize(line))
    if not tokens:
        raise ParseError("Say something!")
    verb_tok, rest = tokens[0], tokens[1:]
    verb = verb_tok.text
    noun: list[Token] = []
    indirect: list[Token] = []
    prep = ""
    for i, t in enumerate(rest):
        if not t.quoted and t.text in PROTECTED and i > 0 or (
            not t.quoted and t.text in PROTECTED and i == 0 and len(rest) > 1
        ):
            prep = t.text
            indirect = rest[i + 1:]
            break
        noun.append(t)
    return Command(verb, _phrase(noun), prep, _phrase(indirect), line.strip())
