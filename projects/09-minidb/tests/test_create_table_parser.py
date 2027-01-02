import unittest

from minidb.create_table_parser import parse_create_table
from minidb.printer import to_sql
from minidb.stream import ParseError


class CreateTableTests(unittest.TestCase):
    def test_basic(self):
        s = parse_create_table("CREATE TABLE t (id INTEGER, name TEXT)")
        self.assertEqual(s.name, "t")
        self.assertEqual(s.column_names(), ("id", "name"))
        self.assertEqual(s.columns[0].type_name, "INTEGER")

    def test_constraints(self):
        s = parse_create_table(
            "CREATE TABLE t (id INTEGER PRIMARY KEY, n TEXT NOT NULL UNIQUE, r REAL DEFAULT 1.5)")
        a, b, c = s.columns
        self.assertTrue(a.primary_key)
        self.assertTrue(b.not_null and b.unique)
        self.assertIsNotNone(c.default)
        self.assertEqual(s.primary_key(), "id")

    def test_if_not_exists(self):
        s = parse_create_table("create table if not exists t (a boolean);")
        self.assertTrue(s.if_not_exists)
        self.assertEqual(s.columns[0].type_name, "BOOLEAN")

    def test_roundtrip(self):
        src = "CREATE TABLE t (id INTEGER PRIMARY KEY NOT NULL, n TEXT UNIQUE DEFAULT 'x');"
        self.assertEqual(to_sql(parse_create_table(src)), src)

    def test_default_negative(self):
        s = parse_create_table("CREATE TABLE t (a INTEGER DEFAULT -1)")
        self.assertIsNotNone(s.columns[0].default)

    def test_duplicate_column(self):
        with self.assertRaises(ParseError):
            parse_create_table("CREATE TABLE t (a INTEGER, A TEXT)")

    def test_two_primary_keys(self):
        with self.assertRaises(ParseError):
            parse_create_table("CREATE TABLE t (a INTEGER PRIMARY KEY, b INTEGER PRIMARY KEY)")

    def test_unknown_type(self):
        with self.assertRaises(ParseError):
            parse_create_table("CREATE TABLE t (a BLOB)")

    def test_missing_paren(self):
        with self.assertRaises(ParseError):
            parse_create_table("CREATE TABLE t (a INTEGER")

    def test_trailing_garbage(self):
        with self.assertRaises(ParseError):
            parse_create_table("CREATE TABLE t (a INTEGER) x")


if __name__ == "__main__":
    unittest.main()
