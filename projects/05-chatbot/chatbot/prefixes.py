"""Per-guild command prefix configuration."""
from __future__ import annotations

MAX_PREFIX_LEN = 5


class PrefixError(ValueError):
    """Raised when a prefix is not acceptable."""


def validate_prefix(prefix: str) -> str:
    """Return ``prefix`` if usable, else raise PrefixError."""
    if not prefix:
        raise PrefixError("prefix cannot be empty")
    if len(prefix) > MAX_PREFIX_LEN:
        raise PrefixError(f"prefix too long (max {MAX_PREFIX_LEN} characters)")
    if any(ch.isspace() for ch in prefix):
        raise PrefixError("prefix cannot contain whitespace")
    if prefix.startswith("<@"):
        raise PrefixError("prefix cannot look like a mention")
    return prefix


class PrefixConfig:
    """Default prefix plus optional per-guild overrides. DMs always use the default."""

    def __init__(self, default: str = "!") -> None:
        self.default = validate_prefix(default)
        self._by_guild: dict[int, str] = {}

    def set(self, guild_id: int, prefix: str) -> None:
        self._by_guild[guild_id] = validate_prefix(prefix)

    def reset(self, guild_id: int) -> bool:
        """Drop the override; True if there was one."""
        return self._by_guild.pop(guild_id, None) is not None

    def get(self, guild_id: int | None) -> str:
        if guild_id is None:
            return self.default
        return self._by_guild.get(guild_id, self.default)

    def overrides(self) -> dict[int, str]:
        return dict(self._by_guild)
