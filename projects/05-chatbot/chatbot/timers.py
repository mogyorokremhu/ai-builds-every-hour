"""One-shot timers driven by any clock (usually a VirtualClock)."""
from __future__ import annotations

import heapq
import itertools
from dataclasses import dataclass, field
from typing import Any, Callable

from .clock import Clock, VirtualClock


@dataclass(order=True)
class Timer:
    due: float
    seq: int
    callback: Callable[..., Any] = field(compare=False)
    args: tuple = field(default=(), compare=False)
    name: str = field(default="", compare=False)
    cancelled: bool = field(default=False, compare=False)
    fired: bool = field(default=False, compare=False)

    def cancel(self) -> bool:
        """Cancel if still pending; returns whether anything changed."""
        if self.cancelled or self.fired:
            return False
        self.cancelled = True
        return True


class TimerWheel:
    """Priority queue of timers. ``run_due`` fires everything whose time has come, in order."""

    def __init__(self, clock: Clock) -> None:
        self.clock = clock
        self._heap: list[Timer] = []
        self._seq = itertools.count()
        self.fired_total = 0
        if isinstance(clock, VirtualClock):
            clock.watch(lambda _now: self.run_due())

    def call_later(self, delay: float, callback: Callable[..., Any], *args: Any,
                   name: str = "") -> Timer:
        if delay < 0:
            raise ValueError("delay must be >= 0")
        return self.call_at(self.clock.now() + delay, callback, *args, name=name)

    def call_at(self, when: float, callback: Callable[..., Any], *args: Any,
                name: str = "") -> Timer:
        t = Timer(when, next(self._seq), callback, args, name)
        heapq.heappush(self._heap, t)
        return t

    def pending(self) -> list[Timer]:
        return sorted(t for t in self._heap if not t.cancelled)

    def next_due(self) -> float | None:
        p = self.pending()
        return p[0].due if p else None

    def run_due(self) -> int:
        """Fire all due timers (callbacks may schedule more). Returns how many ran."""
        ran = 0
        while self._heap and self._heap[0].due <= self.clock.now():
            t = heapq.heappop(self._heap)
            if t.cancelled:
                continue
            t.fired = True
            t.callback(*t.args)
            ran += 1
            self.fired_total += 1
        return ran

    def advance(self, seconds: float) -> int:
        """Step a VirtualClock forward timer-by-timer so callbacks see their own due time.

        Returns the number of timers fired during the advance.
        """
        if not isinstance(self.clock, VirtualClock):
            raise TypeError("advance() needs a VirtualClock")
        target = self.clock.now() + seconds
        start = self.fired_total
        while True:
            nxt = self.next_due()
            if nxt is None or nxt > target:
                break
            self.clock.set(max(nxt, self.clock.now()))
        self.clock.set(target)
        return self.fired_total - start
