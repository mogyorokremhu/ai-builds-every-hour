import json
import os
import tempfile
import unittest

from chatbot.jsonstore import JsonFileStore
from chatbot.sqlitestore import SqliteStore
from chatbot.store import MemoryStore, StoreError


class StoreContract:
    """Shared behaviour every backend must satisfy."""

    def make(self):
        raise NotImplementedError

    def test_get_set_default(self):
        s = self.make()
        self.assertIsNone(s.get("a"))
        self.assertEqual(s.get("a", 5), 5)
        s.set("a", {"x": [1, 2]})
        self.assertEqual(s.get("a"), {"x": [1, 2]})

    def test_values_are_copied(self):
        s = self.make()
        v = {"l": [1]}
        s.set("k", v)
        v["l"].append(2)
        s.get("k")["l"].append(3)
        self.assertEqual(s.get("k"), {"l": [1]})

    def test_stored_none_is_present(self):
        s = self.make()
        s.set("n", None)
        self.assertTrue(s.has("n"))
        self.assertTrue(s.delete("n"))
        self.assertFalse(s.has("n"))
        self.assertFalse(s.delete("n"))

    def test_keys_prefix_sorted(self):
        s = self.make()
        s.update({"b:2": 1, "a": 1, "b:1": 1})
        self.assertEqual(s.keys(), ["a", "b:1", "b:2"])
        self.assertEqual(s.keys("b:"), ["b:1", "b:2"])
        self.assertEqual(list(s.items("b:")), [("b:1", 1), ("b:2", 1)])

    def test_incr_and_clear(self):
        s = self.make()
        self.assertEqual(s.incr("c"), 1)
        self.assertEqual(s.incr("c", 4), 5)
        s.set("t", "x")
        with self.assertRaises(StoreError):
            s.incr("t")
        s.update({"g:1": 1, "g:2": 2})
        self.assertEqual(s.clear("g:"), 2)
        self.assertEqual(s.keys(), ["c", "t"])

    def test_bad_input(self):
        s = self.make()
        for bad in ("", None, 3):
            with self.assertRaises(StoreError):
                s.set(bad, 1)
        with self.assertRaises(StoreError):
            s.set("k", {1, 2})
        with self.assertRaises(StoreError):
            s.set("k", object())

    def test_namespace(self):
        s = self.make()
        ns = s.namespace("guild:1")
        ns.set("prefix", "!")
        self.assertEqual(s.get("guild:1:prefix"), "!")
        self.assertEqual(ns.keys(), ["prefix"])
        s.set("guild:2:prefix", "?")
        self.assertEqual(ns.clear(), 1)
        self.assertEqual(s.get("guild:2:prefix"), "?")


class MemoryStoreTests(StoreContract, unittest.TestCase):
    def make(self):
        return MemoryStore()


class JsonStoreTests(StoreContract, unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "db.json")

    def tearDown(self):
        self.dir.cleanup()

    def make(self):
        return JsonFileStore(self.path)

    def test_persists_across_instances(self):
        JsonFileStore(self.path).set("a", [1, 2])
        self.assertEqual(JsonFileStore(self.path).get("a"), [1, 2])

    def test_batch_context_writes_once(self):
        s = JsonFileStore(self.path)
        with s:
            s.set("a", 1)
            s.set("b", 2)
            self.assertFalse(os.path.exists(self.path))
        self.assertEqual(JsonFileStore(self.path).keys(), ["a", "b"])

    def test_no_temp_files_left(self):
        s = JsonFileStore(self.path)
        s.set("a", 1)
        s.delete("a")
        self.assertEqual(os.listdir(self.dir.name), ["db.json"])

    def test_corrupt_or_wrong_version(self):
        with open(self.path, "w") as fh:
            fh.write("{nope")
        with self.assertRaises(StoreError):
            JsonFileStore(self.path)
        with open(self.path, "w") as fh:
            json.dump({"version": 99, "data": {}}, fh)
        with self.assertRaises(StoreError):
            JsonFileStore(self.path)


class SqliteStoreTests(StoreContract, unittest.TestCase):
    def make(self):
        return SqliteStore(":memory:")

    def test_persists_across_connections(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "db.sqlite")
            a = SqliteStore(path)
            a.set("g:1", {"p": "!"})
            a.close()
            b = SqliteStore(path)
            self.assertEqual(b.get("g:1"), {"p": "!"})
            b.close()

    def test_transaction_rollback(self):
        s = self.make()
        s.set("a", 1)
        with self.assertRaises(RuntimeError):
            with s:
                s.set("a", 2)
                s.set("b", 3)
                raise RuntimeError
        self.assertEqual(s.get("a"), 1)
        self.assertFalse(s.has("b"))

    def test_nested_transaction_commits_once(self):
        s = self.make()
        with s:
            with s:
                s.set("x", 1)
            s.set("y", 2)
        self.assertEqual(s.keys(), ["x", "y"])

    def test_prefix_with_sql_wildcards(self):
        s = self.make()
        s.set("a%b", 1)
        s.set("axb", 2)
        s.set("a_b", 3)
        self.assertEqual(s.keys("a%"), ["a%b"])
        self.assertEqual(s.keys("a_"), ["a_b"])


if __name__ == "__main__":
    unittest.main()
