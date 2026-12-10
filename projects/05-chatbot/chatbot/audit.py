"""Audit trail of commands denied by checks (who tried what, where, and why)."""
from __future__ import annotations

import json
import time
from collections import Counter, deque
from dataclasses import asdict, dataclass
from typing import Any, Callable, Iterator


@dataclass(frozen=True)
class AuditEntry:
    """One denied command attempt."""

    seq: int
    timestamp: float
    command: str
    user_id: int
    user_name: str
    guild_id: int | None
    channel_id: int | None
    check: str
    reason: str

    def render(self) -> str:
        where = f"guild {self.guild_id}" if self.guild_id is not None else "DM"
        return (f"#{self.seq} {self.user_name} ({self.user_id}) denied `{self.command}` "
                f"in {where} by {self.check or 'check'}: {self.reason}")


class AuditLog:
    """Bounded in-memory log of denied commands with simple queries and JSON export."""

    def __init__(self, capacity: int = 500, clock: Callable[[], float] = time.time) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self._clock = clock
        self._entries: deque[AuditEntry] = deque(maxlen=capacity)
        self._seq = 0

    def __len__(self) -> int:
        return len(self._entries)

    def __iter__(self) -> Iterator[AuditEntry]:
        return iter(self._entries)

    def record(self, ctx: Any, command: str, exc: Any) -> AuditEntry:
        """Log a denial raised while ``ctx.author`` tried to run ``command``."""
        self._seq += 1
        entry = AuditEntry(
            seq=self._seq, timestamp=self._clock(), command=command,
            user_id=ctx.author.id, user_name=ctx.author.name,
            guild_id=ctx.channel.guild_id, channel_id=getattr(ctx.channel, "id", None),
            check=getattr(exc, "check", ""), reason=str(exc))
        self._entries.append(entry)
        return entry

    def query(self, *, user_id: int | None = None, command: str | None = None,
              guild_id: int | None = None, check: str | None = None,
              since: float | None = None, limit: int | None = None) -> list[AuditEntry]:
        """Newest-first entries matching every given filter."""
        out: list[AuditEntry] = []
        for e in reversed(self._entries):
            if user_id is not None and e.user_id != user_id:
                continue
            if command is not None and e.command != command:
                continue
            if guild_id is not None and e.guild_id != guild_id:
                continue
            if check is not None and e.check != check:
                continue
            if since is not None and e.timestamp < since:
                continue
            out.append(e)
            if limit is not None and len(out) >= limit:
                break
        return out

    def summary(self) -> dict[str, list[tuple[Any, int]]]:
        """Top offenders, commands and checks by denial count."""
        return {
            "users": Counter(e.user_name for e in self._entries).most_common(5),
            "commands": Counter(e.command for e in self._entries).most_common(5),
            "checks": Counter(e.check for e in self._entries).most_common(5),
        }

    def clear(self) -> int:
        n = len(self._entries)
        self._entries.clear()
        return n

    def to_json(self) -> str:
        return json.dumps([asdict(e) for e in self._entries], indent=2)

    @classmethod
    def from_json(cls, text: str, capacity: int = 500) -> "AuditLog":
        log = cls(capacity)
        for raw in json.loads(text):
            log._entries.append(AuditEntry(**raw))
            log._seq = max(log._seq, raw["seq"])
        return log
