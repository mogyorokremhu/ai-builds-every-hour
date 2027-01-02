import unittest

from minidb import ast as A
from minidb.printer import to_sql
from minidb.select_parser import parse_select
from minidb.stream import ParseError


class OrderLimitTests(unittest.TestCase):
    def test_order_by_default_asc(self):
        s = parse_select("SELECT a FROM t ORDER BY a")
        self.assertEqual(s.order_by, (A.OrderItem(A.Column("a"), False),))

    def test_order_by_desc_and_asc_multi(self):
        s = parse_select("SELECT a FROM t ORDER BY a DESC, b ASC, c")
        self.assertEqual([o.descending for o in s.order_by], [True, False, False])

    def test_order_by_expression(self):
        s = parse_select("SELECT a FROM t ORDER BY a + b * 2 DESC")
        self.assertEqual(s.order_by[0].expr.op, "+")

    def test_limit_and_offset(self):
        s = parse_select("SELECT a FROM t LIMIT 10 OFFSET 5")
        self.assertEqual((s.limit, s.offset), (10, 5))

    def test_limit_only(self):
        s = parse_select("SELECT a FROM t LIMIT 3;")
        self.assertEqual((s.limit, s.offset), (3, None))

    def test_offset_without_limit(self):
        s = parse_select("SELECT a FROM t OFFSET 2")
        self.assertEqual((s.limit, s.offset), (None, 2))

    def test_comma_form(self):
        s = parse_select("SELECT a FROM t LIMIT 5, 10")
        self.assertEqual((s.limit, s.offset), (10, 5))

    def test_full_clause_order(self):
        s = parse_select("SELECT a FROM t WHERE a > 1 ORDER BY a DESC LIMIT 2 OFFSET 1")
        self.assertIsNotNone(s.where)
        self.assertEqual((s.limit, s.offset), (2, 1))

    def test_errors(self):
        for bad in ("SELECT a FROM t LIMIT x", "SELECT a FROM t ORDER a",
                    "SELECT a FROM t LIMIT 1, 2 OFFSET 3", "SELECT a FROM t LIMIT -1"):
            with self.assertRaises(ParseError, msg=bad):
                parse_select(bad)

    def test_roundtrip(self):
        src = "SELECT a FROM t ORDER BY a DESC LIMIT 2 OFFSET 1"
        s = parse_select(src)
        self.assertEqual(parse_select(to_sql(s)), s)


if __name__ == "__main__":
    unittest.main()
