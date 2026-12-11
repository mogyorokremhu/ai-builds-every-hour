"""SQLite-backed :class:`KeyValueStore` using only the standard library.

Values are stored as JSON text in a single ``kv`` table. Use ``":memory:"`` for a
throwaway database. ``with store:`` wraps several writes in one transaction.
"""
from __future__ import annotations

import json
import sqlite3
from typing import Any

from .store import KeyValueStore, StoreError, check_key, check_value

_SCHEMA = "CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT NOT NULL) WITHOUT ROWID"


class SqliteStore(KeyValueStore):
    """Durable key-value store in a SQLite file."""

    def __init__(self, path: str = ":memory:") -> None:
        try:
            self._db = sqlite3.connect(path, isolation_level=None)
            self._db.execute(_SCHEMA)
        except sqlite3.Error as exc:
            raise StoreError(f"cannot open sqlite store {path!r}: {exc}") from exc
        self._depth = 0

    def get(self, key: str, default: Any = None) -> Any:
        row = self._db.execute("SELECT value FROM kv WHERE key = ?", (check_key(key),)).fetchone()
        return json.loads(row[0]) if row else default

    def set(self, key: str, value: Any) -> None:
        check_key(key)
        text = json.dumps(check_value(value), sort_keys=True)
        self._db.execute("INSERT OR REPLACE INTO kv (key, value) VALUES (?, ?)", (key, text))

    def delete(self, key: str) -> bool:
        cur = self._db.execute("DELETE FROM kv WHERE key = ?", (check_key(key),))
        return cur.rowcount > 0

    def keys(self, prefix: str = "") -> list[str]:
        # substr comparison avoids LIKE wildcard escaping problems with '%' and '_'
        n = len(prefix)
        rows = self._db.execute(
            "SELECT key FROM kv WHERE substr(key, 1, ?) = ? ORDER BY key", (n, prefix)
        ).fetchall()
        return [r[0] for r in rows]

    def incr(self, key: str, by: int = 1) -> int:
        with self:
            return super().incr(key, by)

    def __enter__(self) -> "SqliteStore":
        if self._depth == 0:
            self._db.execute("BEGIN")
        self._depth += 1
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self._depth -= 1
        if self._depth == 0:
            self._db.execute("ROLLBACK" if exc_type else "COMMIT")

    def close(self) -> None:
        self._db.close()
