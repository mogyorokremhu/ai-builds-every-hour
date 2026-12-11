"""Key-value store interface plus an in-memory reference backend.

Keys are non-empty strings; namespaces are expressed with ``:`` separators
(for example ``guild:42:settings``). Values must be JSON-safe (None, bool, int, float,
str, list, dict with str keys). Backends copy values in and out so callers can never
mutate stored state by accident.
"""
from __future__ import annotations

import copy
import json
from abc import ABC, abstractmethod
from typing import Any, Iterator


class StoreError(Exception):
    """Raised for invalid keys, unserialisable values or backend failures."""


def check_key(key: object) -> str:
    """Validate a key and return it."""
    if not isinstance(key, str) or not key:
        raise StoreError(f"key must be a non-empty string, got {key!r}")
    return key


def check_value(value: Any) -> Any:
    """Make sure a value survives a JSON round trip; return a deep copy."""
    try:
        return json.loads(json.dumps(value))
    except (TypeError, ValueError) as exc:
        raise StoreError(f"value is not JSON-safe: {exc}") from exc


class KeyValueStore(ABC):
    """Abstract store. Backends implement get/set/delete/keys; the rest is derived."""

    @abstractmethod
    def get(self, key: str, default: Any = None) -> Any: ...

    @abstractmethod
    def set(self, key: str, value: Any) -> None: ...

    @abstractmethod
    def delete(self, key: str) -> bool:
        """Remove ``key``; return True if it existed."""

    @abstractmethod
    def keys(self, prefix: str = "") -> list[str]:
        """Sorted keys starting with ``prefix``."""

    def has(self, key: str) -> bool:
        sentinel = object()
        return self.get(key, sentinel) is not sentinel

    def items(self, prefix: str = "") -> Iterator[tuple[str, Any]]:
        for k in self.keys(prefix):
            yield k, self.get(k)

    def update(self, mapping: dict[str, Any]) -> None:
        for k, v in mapping.items():
            self.set(k, v)

    def incr(self, key: str, by: int = 1) -> int:
        """Add ``by`` to an integer value (missing keys start at 0)."""
        cur = self.get(key, 0)
        if isinstance(cur, bool) or not isinstance(cur, int):
            raise StoreError(f"value at {key!r} is not an int")
        self.set(key, cur + by)
        return cur + by

    def clear(self, prefix: str = "") -> int:
        """Delete every key under ``prefix``; return how many were removed."""
        n = 0
        for k in self.keys(prefix):
            n += self.delete(k)
        return n

    def namespace(self, prefix: str) -> "NamespacedStore":
        return NamespacedStore(self, prefix)


class MemoryStore(KeyValueStore):
    """Dict-backed store, handy for tests and as a cache."""

    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def get(self, key: str, default: Any = None) -> Any:
        check_key(key)
        return copy.deepcopy(self._data[key]) if key in self._data else default

    def set(self, key: str, value: Any) -> None:
        self._data[check_key(key)] = check_value(value)

    def delete(self, key: str) -> bool:
        return self._data.pop(check_key(key), _MISSING) is not _MISSING

    def keys(self, prefix: str = "") -> list[str]:
        return sorted(k for k in self._data if k.startswith(prefix))


_MISSING = object()


class NamespacedStore(KeyValueStore):
    """A view of another store where every key is prefixed with ``<prefix>:``."""

    def __init__(self, inner: KeyValueStore, prefix: str) -> None:
        self._inner = inner
        self._p = check_key(prefix).rstrip(":") + ":"

    def get(self, key: str, default: Any = None) -> Any:
        return self._inner.get(self._p + check_key(key), default)

    def set(self, key: str, value: Any) -> None:
        self._inner.set(self._p + check_key(key), value)

    def delete(self, key: str) -> bool:
        return self._inner.delete(self._p + check_key(key))

    def keys(self, prefix: str = "") -> list[str]:
        n = len(self._p)
        return [k[n:] for k in self._inner.keys(self._p + prefix)]
