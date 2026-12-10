"""Shell-like command line tokenising and prefix/command parsing."""
from __future__ import annotations

from dataclasses import dataclass, field


class ParseError(ValueError):
    """Raised when a command line cannot be parsed."""


@dataclass
class ParsedCommand:
    name: str
    args: list[str] = field(default_factory=list)
    flags: dict[str, str | bool] = field(default_factory=dict)


def tokenize(text: str) -> list[str]:
    """Split on whitespace, honouring "double" and 'single' quotes and backslash escapes."""
    tokens: list[str] = []
    buf: list[str] = []
    quote: str | None = None
    has_token = False
    i = 0
    while i < len(text):
        c = text[i]
        if c == "\\" and quote != "'":
            if i + 1 >= len(text):
                raise ParseError("dangling backslash")
            buf.append(text[i + 1])
            has_token = True
            i += 2
            continue
        if quote:
            if c == quote:
                quote = None
            else:
                buf.append(c)
        elif c in "\"'":
            quote = c
            has_token = True
        elif c.isspace():
            if has_token:
                tokens.append("".join(buf))
                buf, has_token = [], False
        else:
            buf.append(c)
            has_token = True
        i += 1
    if quote:
        raise ParseError(f"unterminated {quote} quote")
    if has_token:
        tokens.append("".join(buf))
    return tokens


def parse_command(text: str, prefix: str = "!") -> ParsedCommand | None:
    """Parse a message into a command; None if it does not start with the prefix.

    ``--flag`` is True, ``--key=value`` sets a value, ``--`` ends flag parsing.
    """
    text = text.strip()
    if not text.startswith(prefix) or len(text) == len(prefix):
        return None
    tokens = tokenize(text[len(prefix):])
    if not tokens:
        return None
    cmd = ParsedCommand(name=tokens[0].lower())
    rest = tokens[1:]
    for n, tok in enumerate(rest):
        if tok == "--":
            cmd.args.extend(rest[n + 1:])
            break
        if tok.startswith("--") and len(tok) > 2:
            key, eq, val = tok[2:].partition("=")
            cmd.flags[key] = val if eq else True
        else:
            cmd.args.append(tok)
    return cmd
