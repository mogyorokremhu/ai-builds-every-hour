"""Differential tests: every store backend must behave identically."""
import os
import random
import tempfile
import unittest

from chatbot.jsonstore import JsonFileStore
from chatbot.migrations import migrator
from chatbot.settings import GuildSettings
from chatbot.sqlitestore import SqliteStore
from chatbot.store import MemoryStore, StoreError

KEYS = ["a", "b", "g:1:x", "g:1:y", "g:2:x", "a%b", "a_b", "z"]
VALUES = [0, 1, -5, "s", "", None, True, [1, 2], {"k": [1, {"n": None}]}, 2.5]


def backends(tmp):
    return {
        "memory": MemoryStore(),
        "json": JsonFileStore(os.path.join(tmp, "db.json")),
        "sqlite": SqliteStore(os.path.join(tmp, "db.sqlite")),
    }


def apply(store, op):
    kind, key, value = op
    try:
        if kind == "set":
            return store.set(key, value)
        if kind == "get":
            return store.get(key, "<default>")
        if kind == "delete":
            return store.delete(key)
        if kind == "incr":
            return store.incr(key, value)
        if kind == "keys":
            return store.keys(key)
        if kind == "clear":
            return store.clear(key)
        if kind == "has":
            return store.has(key)
    except StoreError as exc:
        return ("StoreError", type(exc).__name__)
    raise AssertionError(kind)


def random_ops(seed, n=300):
    rng = random.Random(seed)
    prefixes = ["", "g:", "g:1:", "a", "a%", "a_", "q"]
    for _ in range(n):
        kind = rng.choice(["set", "set", "get", "delete", "incr", "keys", "clear", "has"])
        if kind in ("keys", "clear"):
            yield (kind, rng.choice(prefixes), None)
        elif kind == "incr":
            yield (kind, rng.choice(KEYS), rng.randint(-3, 3))
        else:
            yield (kind, rng.choice(KEYS), rng.choice(VALUES))


class EquivalenceTests(unittest.TestCase):
    def test_random_operation_sequences_agree(self):
        for seed in range(8):
            with tempfile.TemporaryDirectory() as tmp:
                stores = backends(tmp)
                for op in random_ops(seed):
                    results = {name: apply(s, op) for name, s in stores.items()}
                    self.assertEqual(len({repr(r) for r in results.values()}), 1,
                                     f"seed {seed} op {op}: {results}")
                snaps = {n: list(s.items()) for n, s in stores.items()}
                self.assertEqual(snaps["memory"], snaps["json"])
                self.assertEqual(snaps["memory"], snaps["sqlite"])

    def test_durable_backends_survive_reopen(self):
        with tempfile.TemporaryDirectory() as tmp:
            stores = backends(tmp)
            for op in random_ops(99, 150):
                for s in stores.values():
                    apply(s, op)
            expected = list(stores["memory"].items())
            stores["sqlite"].close()
            self.assertEqual(list(JsonFileStore(os.path.join(tmp, "db.json")).items()), expected)
            again = SqliteStore(os.path.join(tmp, "db.sqlite"))
            self.assertEqual(list(again.items()), expected)
            again.close()

    def test_guild_settings_and_migrations_on_every_backend(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, store in backends(tmp).items():
                with self.subTest(backend=name):
                    store.set("prefix:5", "?")
                    store.set("guild:5:settings:welcome", "on")
                    migrator.run(store)
                    g = GuildSettings(store, 5)
                    self.assertEqual(g.get("prefix"), "?")
                    self.assertTrue(g.get("welcome_enabled"))
                    g.set("language", "HU")
                    self.assertEqual(g.overrides()["language"], "hu")
                    self.assertEqual(migrator.pending(store), [])
                    self.assertEqual(migrator.run(store), [])


if __name__ == "__main__":
    unittest.main()
