"""JSON-file backend for the key-value store.

The whole store lives in one JSON document ``{"version": 1, "data": {...}}``. Writes go to a
temp file in the same directory and are renamed over the target, so a crash never leaves a
half-written file. With ``autosave=False`` call :meth:`JsonFileStore.flush` yourself (or use
the store as a context manager) to batch many writes into one disk write.
"""
from __future__ import annotations

import json
import os
import tempfile
from typing import Any

from .store import KeyValueStore, StoreError, check_key, check_value

VERSION = 1


class JsonFileStore(KeyValueStore):
    """Key-value store persisted atomically to a JSON file."""
    def __init__(self, path: str, autosave: bool = True) -> None:
        self.path = path
        self.autosave = autosave
        self._dirty = False
        self._data: dict[str, Any] = {}
        self._load()

    def _load(self) -> None:
        if not os.path.exists(self.path):
            return
        try:
            with open(self.path, encoding="utf-8") as fh:
                doc = json.load(fh)
        except (OSError, ValueError) as exc:
            raise StoreError(f"cannot read {self.path}: {exc}") from exc
        if not isinstance(doc, dict) or doc.get("version") != VERSION \
                or not isinstance(doc.get("data"), dict):
            raise StoreError(f"{self.path}: not a version {VERSION} store file")
        self._data = doc["data"]

    def flush(self) -> None:
        """Write pending changes to disk atomically (no-op when clean)."""
        if not self._dirty:
            return
        directory = os.path.dirname(os.path.abspath(self.path))
        fd, tmp = tempfile.mkstemp(dir=directory, prefix=".store-", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump({"version": VERSION, "data": self._data}, fh,
                          sort_keys=True, indent=1)
            os.replace(tmp, self.path)
        except BaseException:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise
        self._dirty = False

    def _touch(self) -> None:
        self._dirty = True
        if self.autosave:
            self.flush()

    def get(self, key: str, default: Any = None) -> Any:
        check_key(key)
        if key not in self._data:
            return default
        return json.loads(json.dumps(self._data[key]))

    def set(self, key: str, value: Any) -> None:
        self._data[check_key(key)] = check_value(value)
        self._touch()

    def delete(self, key: str) -> bool:
        check_key(key)
        existed = key in self._data
        if existed:
            del self._data[key]
            self._touch()
        return existed

    def keys(self, prefix: str = "") -> list[str]:
        return sorted(k for k in self._data if k.startswith(prefix))

    def __enter__(self) -> "JsonFileStore":
        self._saved_autosave, self.autosave = self.autosave, False
        return self

    def __exit__(self, *exc) -> None:
        self.autosave = self._saved_autosave
        if exc[0] is None:
            self.flush()
