import unittest

from minidb.index_drop_parser import parse_create_index, parse_drop_index, parse_drop_table
from minidb.printer import to_sql
from minidb.stream import ParseError


class DropCreateIndexTests(unittest.TestCase):
    def test_drop_table(self):
        s = parse_drop_table("DROP TABLE users")
        self.assertEqual((s.name, s.if_exists), ("users", False))

    def test_drop_table_if_exists(self):
        self.assertTrue(parse_drop_table("drop table if exists t;").if_exists)

    def test_drop_index(self):
        s = parse_drop_index("DROP INDEX IF EXISTS idx_a")
        self.assertEqual((s.name, s.if_exists), ("idx_a", True))

    def test_create_index(self):
        s = parse_create_index("CREATE INDEX i ON t (a)")
        self.assertEqual((s.name, s.table, s.columns, s.unique), ("i", "t", ("a",), False))

    def test_unique_multi_column(self):
        s = parse_create_index("CREATE UNIQUE INDEX IF NOT EXISTS i ON t (a, b, c);")
        self.assertTrue(s.unique and s.if_not_exists)
        self.assertEqual(s.columns, ("a", "b", "c"))

    def test_roundtrip(self):
        for src in ("DROP TABLE IF EXISTS t;", "DROP INDEX i;"):
            node = parse_drop_table(src) if "TABLE" in src else parse_drop_index(src)
            self.assertEqual(to_sql(node), src)
        n = parse_create_index("CREATE UNIQUE INDEX i ON t (a, b)")
        self.assertEqual(parse_create_index(to_sql(n)), n)

    def test_errors(self):
        for f, src in ((parse_drop_table, "DROP TABLE"),
                       (parse_drop_table, "DROP TABLE t extra"),
                       (parse_drop_index, "DROP INDEX IF i"),
                       (parse_create_index, "CREATE INDEX i ON t ()"),
                       (parse_create_index, "CREATE INDEX i t (a)"),
                       (parse_create_index, "CREATE INDEX i ON t (a, A)")):
            with self.assertRaises(ParseError, msg=src):
                f(src)


if __name__ == "__main__":
    unittest.main()
