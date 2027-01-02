import unittest

from minidb import ast as A
from minidb.parser import parse_expression
from minidb.printer import to_sql
from minidb.stream import ParseError


def col(n):
    return A.Column(n)


class LogicTests(unittest.TestCase):
    def test_and_binds_tighter_than_or(self):
        e = parse_expression("a OR b AND c")
        self.assertEqual(e, A.BinaryOp("OR", col("a"), A.BinaryOp("AND", col("b"), col("c"))))

    def test_left_associative(self):
        e = parse_expression("a AND b AND c")
        self.assertEqual(e, A.BinaryOp("AND", A.BinaryOp("AND", col("a"), col("b")), col("c")))
        e = parse_expression("a OR b OR c")
        self.assertEqual(e.left, A.BinaryOp("OR", col("a"), col("b")))

    def test_not_wraps_comparison(self):
        e = parse_expression("NOT a = 1")
        self.assertEqual(e, A.UnaryOp("NOT", A.BinaryOp("=", col("a"), A.Literal(1))))

    def test_not_tighter_than_and(self):
        e = parse_expression("NOT a AND b")
        self.assertEqual(e, A.BinaryOp("AND", A.UnaryOp("NOT", col("a")), col("b")))

    def test_double_not(self):
        e = parse_expression("NOT NOT a")
        self.assertEqual(e, A.UnaryOp("NOT", A.UnaryOp("NOT", col("a"))))

    def test_comparison_inside_logic(self):
        e = parse_expression("x > 1 AND y <= 2 OR z <> 3")
        self.assertEqual(e.op, "OR")
        self.assertEqual(e.left.op, "AND")

    def test_roundtrip(self):
        for src in ("a OR b AND c", "NOT a = 1 AND b", "NOT NOT x OR y > 2"):
            e = parse_expression(src)
            self.assertEqual(parse_expression(to_sql(e)), e)

    def test_dangling(self):
        for src in ("a AND", "OR a", "NOT"):
            with self.assertRaises(ParseError):
                parse_expression(src)


if __name__ == "__main__":
    unittest.main()
