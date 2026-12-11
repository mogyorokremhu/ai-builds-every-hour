"""Error types for bad user input. All derive from ParseError so one ``except`` catches them."""
from __future__ import annotations

from .parser import ParseError


class UserInputError(ParseError):
    """Base class for errors caused by what the user typed; safe to show in chat."""

    def __init__(self, message: str, *, command: str | None = None, usage: str | None = None) -> None:
        super().__init__(message)
        self.command = command
        self.usage = usage

    def render(self) -> str:
        """Chat-ready message, with the usage line appended when known."""
        text = f"❌ {self.args[0]}"
        if self.usage:
            text += f"\nUsage: `{self.usage}`"
        return text


class UnknownCommand(UserInputError):
    """The invoked command does not exist; may carry close-match suggestions."""
    def __init__(self, name: str, suggestions: list[str] | None = None) -> None:
        msg = f"Unknown command `{name}`."
        if suggestions:
            msg += " Did you mean " + ", ".join(f"`{s}`" for s in suggestions) + "?"
        super().__init__(msg, command=name)
        self.suggestions = suggestions or []


class MissingArgument(UserInputError):
    """A required argument was not supplied."""
    def __init__(self, param: str, **kw) -> None:
        super().__init__(f"Missing required argument `{param}`.", **kw)
        self.param = param


class TooManyArguments(UserInputError):
    """More arguments were supplied than the command accepts."""
    def __init__(self, extra: list[str], **kw) -> None:
        super().__init__(f"Too many arguments (unexpected: {' '.join(extra)}).", **kw)
        self.extra = extra


class BadArgument(UserInputError):
    """An argument could not be converted or failed validation."""
    def __init__(self, param: str, reason: str, **kw) -> None:
        super().__init__(f"Bad value for `{param}`: {reason}", **kw)
        self.param = param
        self.reason = reason
