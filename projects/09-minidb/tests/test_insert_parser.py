import unittest

from minidb import ast as A
from minidb.insert_parser import parse_insert
from minidb.printer import to_sql
from minidb.stream import ParseError


class InsertParserTests(unittest.TestCase):
    def test_single_row_no_columns(self):
        s = parse_insert("INSERT INTO t VALUES (1, 'a')")
        self.assertEqual(s.table, "t")
        self.assertEqual(s.columns, ())
        self.assertEqual(len(s.rows), 1)
        self.assertEqual(len(s.rows[0]), 2)

    def test_column_list(self):
        s = parse_insert("INSERT INTO t (a, b) VALUES (1, 2);")
        self.assertEqual(s.columns, ("a", "b"))

    def test_multi_row(self):
        s = parse_insert("INSERT INTO t (a) VALUES (1), (2), (3)")
        self.assertEqual(len(s.rows), 3)

    def test_expressions_in_values(self):
        s = parse_insert("INSERT INTO t VALUES (1 + 2 * 3, NULL, -4)")
        self.assertEqual(s.rows[0][0].op, "+")

    def test_roundtrip_through_printer(self):
        src = "INSERT INTO t (a, b) VALUES (1, 'x'), (2, 'y');"
        self.assertEqual(to_sql(parse_insert(src)), src)

    def test_row_width_mismatch(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t VALUES (1, 2), (3)")

    def test_column_count_mismatch(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t (a, b) VALUES (1)")

    def test_duplicate_columns(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t (a, A) VALUES (1, 2)")

    def test_empty_row(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t VALUES ()")

    def test_trailing_garbage(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t VALUES (1) extra")

    def test_missing_values(self):
        with self.assertRaises(ParseError):
            parse_insert("INSERT INTO t (a)")


if __name__ == "__main__":
    unittest.main()
