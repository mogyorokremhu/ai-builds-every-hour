"""Clocks: a real wall clock and a manually advanced virtual clock for deterministic tests."""
from __future__ import annotations

import time
from typing import Callable


class Clock:
    """Interface: ``now()`` returns seconds as a float."""

    def now(self) -> float:
        raise NotImplementedError


class SystemClock(Clock):
    """Real time (``time.time``)."""

    def now(self) -> float:
        return time.time()


class VirtualClock(Clock):
    """A clock that only moves when told to; watchers fire at each tick they cross."""

    def __init__(self, start: float = 0.0) -> None:
        self._now = float(start)
        self._watchers: list[Callable[[float], None]] = []

    def now(self) -> float:
        return self._now

    __call__ = now

    def watch(self, fn: Callable[[float], None]) -> None:
        """Call ``fn(new_time)`` after every advance."""
        self._watchers.append(fn)

    def advance(self, seconds: float) -> float:
        if seconds < 0:
            raise ValueError("cannot move a virtual clock backwards")
        return self.set(self._now + seconds)

    def set(self, when: float) -> float:
        if when < self._now:
            raise ValueError("cannot move a virtual clock backwards")
        self._now = float(when)
        for fn in list(self._watchers):
            fn(self._now)
        return self._now
