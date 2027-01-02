import unittest

from minidb import ast as A
from minidb.printer import to_sql
from minidb.select_parser import parse_select
from minidb.stream import ParseError


class SelectParserTests(unittest.TestCase):
    def test_star_from(self):
        s = parse_select("SELECT * FROM users")
        self.assertEqual(s.items, (A.SelectItem(A.Star()),))
        self.assertEqual(s.table, A.TableRef("users"))
        self.assertIsNone(s.where)

    def test_qualified_star(self):
        s = parse_select("SELECT u.* FROM users u")
        self.assertEqual(s.items[0].expr, A.Star("u"))
        self.assertEqual(s.table.alias, "u")

    def test_aliases_with_and_without_as(self):
        s = parse_select("SELECT a AS x, b y, c FROM t AS tt")
        self.assertEqual([i.alias for i in s.items], ["x", "y", None])
        self.assertEqual(s.table.alias, "tt")

    def test_distinct(self):
        self.assertTrue(parse_select("SELECT DISTINCT a FROM t").distinct)
        self.assertFalse(parse_select("SELECT a FROM t").distinct)

    def test_where_expression(self):
        s = parse_select("SELECT a FROM t WHERE a > 1 AND b IS NOT NULL;")
        self.assertEqual(s.where.op, "AND")

    def test_select_without_from(self):
        s = parse_select("SELECT 1 + 2")
        self.assertIsNone(s.table)
        self.assertEqual(s.items[0].expr.op, "+")

    def test_function_items(self):
        s = parse_select("SELECT COUNT(*) AS n FROM t")
        self.assertEqual(s.items[0].alias, "n")

    def test_where_without_from_errors(self):
        with self.assertRaises(ParseError):
            parse_select("SELECT 1 WHERE 1 = 1")

    def test_trailing_garbage_errors(self):
        with self.assertRaises(ParseError):
            parse_select("SELECT a FROM t t2 extra")

    def test_round_trip(self):
        sql = "SELECT DISTINCT a, b AS c FROM t WHERE a > 1;"
        self.assertEqual(to_sql(parse_select(sql)), sql)


if __name__ == "__main__":
    unittest.main()
