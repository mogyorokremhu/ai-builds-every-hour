"""Error handler hooks: global and per-command handlers chosen by exception type."""
from __future__ import annotations

from typing import Any, Callable

Handler = Callable[[Any, BaseException], Any]


class ErrorHooks:
    """Registry of error handlers.

    A handler is called as ``handler(ctx, exc)``. Returning ``True`` marks the error
    as *handled*, which suppresses the bot's default error reply. Lookup goes from
    command-specific handlers to global ones, and within a level from the most
    specific exception class to the least (by MRO distance).
    """

    def __init__(self) -> None:
        self._global: list[tuple[type[BaseException], Handler]] = []
        self._per_command: dict[str, list[tuple[type[BaseException], Handler]]] = {}
        self.failures: list[tuple[str, BaseException]] = []

    def on_error(self, *exc_types: type[BaseException]) -> Callable[[Handler], Handler]:
        """Decorator registering a global handler (default: all ``Exception``)."""
        types = exc_types or (Exception,)

        def deco(fn: Handler) -> Handler:
            for t in types:
                self._global.append((t, fn))
            return fn

        return deco

    def on_command_error(self, command: str, *exc_types: type[BaseException]
                         ) -> Callable[[Handler], Handler]:
        """Decorator registering a handler for one command only."""
        types = exc_types or (Exception,)

        def deco(fn: Handler) -> Handler:
            for t in types:
                self._per_command.setdefault(command, []).append((t, fn))
            return fn

        return deco

    @staticmethod
    def _ordered(entries: list[tuple[type[BaseException], Handler]],
                 exc: BaseException) -> list[Handler]:
        mro = type(exc).__mro__
        scored = [(mro.index(t), i, h) for i, (t, h) in enumerate(entries) if t in mro]
        return [h for _, _, h in sorted(scored, key=lambda s: (s[0], s[1]))]

    def dispatch(self, ctx: Any, exc: BaseException, command: str | None = None) -> bool:
        """Run matching handlers until one reports the error handled."""
        chain: list[Handler] = []
        if command is not None:
            chain += self._ordered(self._per_command.get(command, []), exc)
        chain += self._ordered(self._global, exc)
        for handler in chain:
            try:
                if handler(ctx, exc):
                    return True
            except Exception as inner:  # noqa: BLE001 - a broken handler must not recurse
                self.failures.append((getattr(handler, "__name__", "handler"), inner))
        return False
