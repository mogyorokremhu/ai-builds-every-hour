"""Synchronous event bus: handlers run in priority order, then registration order."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

Handler = Callable[..., Any]


@dataclass
class _Sub:
    event: str
    handler: Handler
    priority: int
    seq: int
    once: bool = False


class EventBus:
    """Async-free dispatch. Lower priority numbers run first; ties keep registration order.

    A handler raising an exception does not stop the others; errors are collected in
    ``self.errors`` as ``(event, handler, exception)`` and also returned by ``emit``.
    """

    def __init__(self) -> None:
        self._subs: dict[str, list[_Sub]] = {}
        self._seq = 0
        self.errors: list[tuple[str, Handler, Exception]] = []

    def on(self, event: str, handler: Handler | None = None, *, priority: int = 0, once: bool = False):
        """Register ``handler``; usable as a decorator when ``handler`` is omitted."""
        def register(fn: Handler) -> Handler:
            self._seq += 1
            subs = self._subs.setdefault(event, [])
            subs.append(_Sub(event, fn, priority, self._seq, once))
            subs.sort(key=lambda s: (s.priority, s.seq))
            return fn
        return register(handler) if handler is not None else register

    def off(self, event: str, handler: Handler) -> bool:
        subs = self._subs.get(event, [])
        keep = [s for s in subs if s.handler is not handler]
        self._subs[event] = keep
        return len(keep) != len(subs)

    def listeners(self, event: str) -> int:
        return len(self._subs.get(event, []))

    def emit(self, event: str, *args: Any, **kwargs: Any) -> list[Any]:
        """Call every handler for ``event``; return the results of handlers that succeeded."""
        results: list[Any] = []
        for sub in list(self._subs.get(event, [])):
            if sub.once:
                self.off(event, sub.handler)
            try:
                results.append(sub.handler(*args, **kwargs))
            except Exception as exc:  # noqa: BLE001 - isolate handler failures
                self.errors.append((event, sub.handler, exc))
        return results
