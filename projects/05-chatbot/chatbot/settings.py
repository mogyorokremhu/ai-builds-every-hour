"""Per-guild settings stored in any KeyValueStore.

Each setting has a name, a default, and a validator/coercer. Values live under
``guild:<id>:settings:<name>`` so one store can serve many guilds. Only values that differ
from the default are kept: resetting a setting just deletes its key.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from .prefixes import PrefixError, validate_prefix
from .store import KeyValueStore


class SettingError(ValueError):
    """Unknown setting name or a value that failed validation."""


def _bool(v: Any) -> bool:
    if isinstance(v, bool):
        return v
    if isinstance(v, str) and v.lower() in ("true", "on", "yes", "1"):
        return True
    if isinstance(v, str) and v.lower() in ("false", "off", "no", "0"):
        return False
    raise SettingError(f"expected on/off, got {v!r}")


def _prefix(v: Any) -> str:
    try:
        return validate_prefix(str(v))
    except PrefixError as exc:
        raise SettingError(str(exc)) from exc


def _lang(v: Any) -> str:
    s = str(v).lower()
    if len(s) != 2 or not s.isalpha():
        raise SettingError("language must be a two-letter code")
    return s


def _channel(v: Any) -> int | None:
    if v is None or str(v).lower() in ("none", "off", ""):
        return None
    try:
        n = int(str(v).strip("<#>"))
    except ValueError:
        raise SettingError(f"not a channel id: {v!r}") from None
    if n <= 0:
        raise SettingError("channel id must be positive")
    return n


@dataclass(frozen=True)
class Setting:
    name: str
    default: Any
    coerce: Callable[[Any], Any]
    description: str = ""


SETTINGS: dict[str, Setting] = {s.name: s for s in [
    Setting("prefix", "!", _prefix, "command prefix"),
    Setting("language", "en", _lang, "two-letter language code"),
    Setting("welcome_enabled", False, _bool, "greet new members"),
    Setting("welcome_channel", None, _channel, "channel for greetings"),
    Setting("mod_log_channel", None, _channel, "channel for moderation logs"),
]}


class GuildSettings:
    """Typed access to one guild's settings."""

    def __init__(self, store: KeyValueStore, guild_id: int) -> None:
        self._store = store
        self.guild_id = guild_id

    def _key(self, name: str) -> str:
        return f"guild:{self.guild_id}:settings:{name}"

    @staticmethod
    def _spec(name: str) -> Setting:
        try:
            return SETTINGS[name]
        except KeyError:
            raise SettingError(f"unknown setting {name!r}") from None

    def get(self, name: str) -> Any:
        spec = self._spec(name)
        return self._store.get(self._key(name), spec.default)

    def set(self, name: str, value: Any) -> Any:
        """Validate and store; returns the coerced value. Setting the default clears it."""
        spec = self._spec(name)
        v = spec.coerce(value)
        if v == spec.default:
            self._store.delete(self._key(name))
        else:
            self._store.set(self._key(name), v)
        return v

    def reset(self, name: str) -> bool:
        self._spec(name)
        return self._store.delete(self._key(name))

    def all(self) -> dict[str, Any]:
        return {n: self.get(n) for n in SETTINGS}

    def overrides(self) -> dict[str, Any]:
        return {n: self._store.get(self._key(n)) for n in SETTINGS if self._store.has(self._key(n))}

    def clear(self) -> int:
        return self._store.clear(f"guild:{self.guild_id}:settings:")
