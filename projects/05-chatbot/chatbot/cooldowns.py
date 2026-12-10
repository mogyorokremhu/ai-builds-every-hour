"""Per-command cooldowns: ``rate`` uses every ``per`` seconds, bucketed by user/channel/guild/global."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from .errors import UserInputError
from .models import Message

BUCKETS = ("user", "channel", "guild", "global")


class CommandOnCooldown(UserInputError):
    """The caller used a command too often; ``retry_after`` is in seconds."""

    def __init__(self, command: str, retry_after: float, bucket: str = "user") -> None:
        super().__init__(f"`{command}` is on cooldown — try again in {retry_after:.1f}s.",
                         command=command)
        self.retry_after = retry_after
        self.bucket = bucket


@dataclass(frozen=True)
class CooldownSpec:
    """Allow ``rate`` successful uses per ``per`` seconds within one ``bucket``."""
    rate: int
    per: float
    bucket: str = "user"

    def __post_init__(self) -> None:
        if self.rate < 1:
            raise ValueError("rate must be at least 1")
        if self.per <= 0:
            raise ValueError("per must be positive")
        if self.bucket not in BUCKETS:
            raise ValueError(f"bucket must be one of {BUCKETS}")


def cooldown(rate: int, per: float, bucket: str = "user") -> Callable[[Any], Any]:
    """Decorator: attach a cooldown to a handler. Put it *under* ``@registry.command``."""
    spec = CooldownSpec(rate, per, bucket)

    def deco(fn: Any) -> Any:
        fn.__cooldown__ = spec
        return fn
    return deco


def bucket_key(bucket: str, message: Message) -> tuple[Any, ...]:
    if bucket == "user":
        return ("u", message.author.id)
    if bucket == "channel":
        return ("c", message.channel.id)
    if bucket == "guild":
        return ("g", message.channel.guild_id if message.channel.guild_id is not None
                else ("dm", message.author.id))
    return ("*",)


class CooldownManager:
    """Sliding-window limiter keyed by (command, bucket). Time comes from message timestamps."""

    def __init__(self) -> None:
        self._overrides: dict[str, CooldownSpec | None] = {}
        self._hits: dict[tuple[Any, ...], list[float]] = {}

    def set(self, command: str, spec: CooldownSpec | None) -> None:
        """Override a command's cooldown (``None`` disables it)."""
        self._overrides[command.lower()] = spec

    def spec_for(self, name: str, callback: Any) -> CooldownSpec | None:
        if name.lower() in self._overrides:
            return self._overrides[name.lower()]
        return getattr(callback, "__cooldown__", None)

    def retry_after(self, name: str, spec: CooldownSpec, message: Message) -> float:
        """Seconds until the next use is allowed (0.0 if allowed now); records nothing."""
        hits = self._live(name, spec, message)
        if len(hits) < spec.rate:
            return 0.0
        return max(0.0, hits[-spec.rate] + spec.per - message.timestamp)

    def acquire(self, name: str, spec: CooldownSpec, message: Message) -> None:
        """Record a use, or raise :class:`CommandOnCooldown`."""
        wait = self.retry_after(name, spec, message)
        if wait > 0:
            raise CommandOnCooldown(name, wait, spec.bucket)
        self._live(name, spec, message).append(message.timestamp)

    def reset(self, name: str | None = None) -> None:
        for key in [k for k in self._hits if name is None or k[0] == name.lower()]:
            del self._hits[key]

    def _live(self, name: str, spec: CooldownSpec, message: Message) -> list[float]:
        key = (name.lower(), *bucket_key(spec.bucket, message))
        hits = self._hits.setdefault(key, [])
        cutoff = message.timestamp - spec.per
        hits[:] = [t for t in hits if t > cutoff]
        return hits
