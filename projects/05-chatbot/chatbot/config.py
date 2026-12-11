"""Configuration loading: JSON or INI files plus ``CHATBOT_*`` environment overrides.

Precedence (low to high): defaults < file < environment < explicit overrides.
"""
from __future__ import annotations

import configparser
import json
from dataclasses import dataclass, field, fields
from typing import Any, Mapping

from .prefixes import PrefixError, validate_prefix

ENV_PREFIX = "CHATBOT_"
_LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


class ConfigError(ValueError):
    """Unreadable file, unknown key or invalid value."""


def _as_bool(v: Any) -> bool:
    if isinstance(v, bool):
        return v
    s = str(v).strip().lower()
    if s in ("1", "true", "yes", "on"):
        return True
    if s in ("0", "false", "no", "off"):
        return False
    raise ConfigError(f"expected a boolean, got {v!r}")


def _as_ids(v: Any) -> tuple[int, ...]:
    items = v if isinstance(v, (list, tuple)) else [p for p in str(v).replace(",", " ").split()]
    try:
        return tuple(int(x) for x in items)
    except (TypeError, ValueError):
        raise ConfigError(f"expected a list of integer ids, got {v!r}") from None


@dataclass(frozen=True)
class BotConfig:
    """Validated bot configuration."""

    prefix: str = "!"
    owner_ids: tuple[int, ...] = ()
    log_level: str = "INFO"
    reply_to_errors: bool = True
    reply_unknown: bool = False
    plugin_dir: str = "plugins"
    store_path: str = ""
    max_messages: int = 10_000

    def __post_init__(self) -> None:
        try:
            validate_prefix(self.prefix)
        except PrefixError as exc:
            raise ConfigError(f"prefix: {exc}") from exc
        if self.log_level not in _LOG_LEVELS:
            raise ConfigError(f"log_level must be one of {', '.join(_LOG_LEVELS)}")
        if self.max_messages <= 0:
            raise ConfigError("max_messages must be positive")

    def to_dict(self) -> dict[str, Any]:
        d = {f.name: getattr(self, f.name) for f in fields(self)}
        d["owner_ids"] = list(self.owner_ids)
        return d


_COERCE = {
    "prefix": str, "owner_ids": _as_ids, "log_level": lambda v: str(v).upper(),
    "reply_to_errors": _as_bool, "reply_unknown": _as_bool, "plugin_dir": str,
    "store_path": str, "max_messages": lambda v: int(v),
}


def build(values: Mapping[str, Any]) -> BotConfig:
    """Coerce raw values (strings are fine) into a ``BotConfig``; unknown keys are errors."""
    out: dict[str, Any] = {}
    for key, raw in values.items():
        if key not in _COERCE:
            raise ConfigError(f"unknown config key: {key!r}")
        try:
            out[key] = _COERCE[key](raw)
        except ConfigError:
            raise
        except (TypeError, ValueError):
            raise ConfigError(f"bad value for {key}: {raw!r}") from None
    return BotConfig(**out)


def parse_text(text: str, fmt: str = "json") -> dict[str, Any]:
    """Parse JSON (object) or INI (``[bot]`` section) text into a raw dict."""
    if fmt == "json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ConfigError(f"invalid JSON: {exc}") from exc
        if not isinstance(data, dict):
            raise ConfigError("JSON config must be an object")
        return data
    if fmt == "ini":
        cp = configparser.ConfigParser(interpolation=None)
        try:
            cp.read_string(text)
        except configparser.Error as exc:
            raise ConfigError(f"invalid INI: {exc}") from exc
        return dict(cp["bot"]) if cp.has_section("bot") else {}
    raise ConfigError(f"unknown format: {fmt!r}")


def from_env(env: Mapping[str, str]) -> dict[str, str]:
    """Collect ``CHATBOT_<KEY>`` variables as raw lowercase-keyed values."""
    return {k[len(ENV_PREFIX):].lower(): v for k, v in env.items() if k.startswith(ENV_PREFIX)}


def load(path: str | None = None, env: Mapping[str, str] | None = None,
         overrides: Mapping[str, Any] | None = None) -> BotConfig:
    """Load config from an optional file, environment mapping and overrides."""
    merged: dict[str, Any] = {}
    if path:
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            raise ConfigError(f"cannot read {path}: {exc}") from exc
        merged.update(parse_text(text, "ini" if path.endswith((".ini", ".cfg")) else "json"))
    if env:
        merged.update(from_env(env))
    if overrides:
        merged.update(overrides)
    return build(merged)
