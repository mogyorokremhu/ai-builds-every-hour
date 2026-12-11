"""Versioned schema migrations for a KeyValueStore.

The schema version lives under ``meta:schema_version``. ``Migrator.run`` applies every
registered migration newer than the stored version, in order, bumping the version after
each one so a crash midway resumes cleanly. Migrations are plain ``fn(store)`` callables.
"""
from __future__ import annotations

from typing import Callable

from .store import KeyValueStore, StoreError

VERSION_KEY = "meta:schema_version"
Migration = Callable[[KeyValueStore], None]


class MigrationError(StoreError):
    """Bad registration or a store newer than this code understands."""


class Migrator:
    """Applies versioned migration steps in order, resumable after a failure."""
    def __init__(self) -> None:
        self._steps: dict[int, tuple[str, Migration]] = {}

    def register(self, version: int, name: str) -> Callable[[Migration], Migration]:
        """Decorator: ``@migrator.register(2, "rename keys")``."""
        if version < 1:
            raise MigrationError("versions start at 1")
        if version in self._steps:
            raise MigrationError(f"version {version} already registered")

        def deco(fn: Migration) -> Migration:
            self._steps[version] = (name, fn)
            return fn
        return deco

    @property
    def latest(self) -> int:
        return max(self._steps, default=0)

    def current(self, store: KeyValueStore) -> int:
        return store.get(VERSION_KEY, 0)

    def pending(self, store: KeyValueStore) -> list[int]:
        cur = self.current(store)
        return sorted(v for v in self._steps if v > cur)

    def run(self, store: KeyValueStore) -> list[str]:
        """Apply pending migrations; return the names applied."""
        cur = self.current(store)
        if cur > self.latest:
            raise MigrationError(f"store is at version {cur}, code only knows {self.latest}")
        expected = list(range(1, self.latest + 1))
        if sorted(self._steps) != expected:
            raise MigrationError("migration versions must be contiguous from 1")
        applied = []
        for v in self.pending(store):
            name, fn = self._steps[v]
            fn(store)
            store.set(VERSION_KEY, v)
            applied.append(name)
        return applied


migrator = Migrator()


@migrator.register(1, "move guild prefixes into settings")
def _prefixes_to_settings(store: KeyValueStore) -> None:
    """Early builds stored ``prefix:<guild>``; settings now use ``guild:<id>:settings:prefix``."""
    for k in store.keys("prefix:"):
        gid = k.split(":", 1)[1]
        store.set(f"guild:{gid}:settings:prefix", store.get(k))
        store.delete(k)


@migrator.register(2, "normalise welcome flag")
def _welcome_flag(store: KeyValueStore) -> None:
    """Version 1 kept ``welcome`` as the strings on/off; settings expect real booleans."""
    for k in store.keys("guild:"):
        if k.endswith(":settings:welcome"):
            val = store.get(k)
            new = k[: -len("welcome")] + "welcome_enabled"
            store.set(new, val in (True, "on", "yes", "true"))
            store.delete(k)
