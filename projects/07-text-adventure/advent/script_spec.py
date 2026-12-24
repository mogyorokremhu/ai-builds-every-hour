"""Machine-readable form of SCRIPTING.md (task 11.1).

The lexer (11.2) and parsers (11.3-11.5) import these tables so the spec lives in one place.
"""
from __future__ import annotations

EVENTS: tuple[str, ...] = ("take", "drop", "enter", "exit", "use", "look", "tick", "say",
                          "before", "after", "instead")
VERB_EVENTS: frozenset[str] = frozenset({"before", "after", "instead"})  # noun = verb or "verb item"
KEYWORDS: frozenset[str] = frozenset({
    "on", "if", "else", "set", "inc", "dec", "say", "move", "to", "end",
    "and", "or", "not", "true", "false", "has", "at", "flag", "random", "win", "lose", "give", "score",
})
BUILTINS: dict[str, int] = {"has": 1, "at": 1, "flag": 1, "random": 1}  # name -> arity
STATEMENTS: tuple[str, ...] = ("say", "set", "inc", "dec", "if", "move", "end", "give", "score")
INDENT = 4

# Binary operators: symbol -> (precedence, python-style meaning). Higher binds tighter.
BINARY_OPS: dict[str, int] = {
    "or": 1, "and": 2,
    "==": 4, "!=": 4, "<": 4, "<=": 4, ">": 4, ">=": 4,
    "+": 5, "-": 5, "*": 6, "/": 6, "%": 6,
}
UNARY_OPS: dict[str, int] = {"not": 3, "-": 7}


def is_identifier(name: str) -> bool:
    """True for a legal variable name that is not a keyword."""
    if not name or name in KEYWORDS:
        return False
    if not (name[0].islower() or name[0] == "_"):
        return False
    return all(c.islower() or c.isdigit() or c == "_" for c in name)


def precedence(op: str, unary: bool = False) -> int:
    """Precedence of an operator; raises KeyError for unknown operators."""
    return (UNARY_OPS if unary else BINARY_OPS)[op]


def arity(builtin: str) -> int:
    """Number of arguments a builtin takes."""
    return BUILTINS[builtin]
