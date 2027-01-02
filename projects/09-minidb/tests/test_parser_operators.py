import unittest

from minidb import ast as A
from minidb.parser import parse_expression
from minidb.printer import to_sql
from minidb.stream import ParseError


class OperatorTests(unittest.TestCase):
    def test_modulo_and_concat(self):
        e = parse_expression("a % 3 + 1")
        self.assertEqual(e.op, "+")
        self.assertEqual(e.left.op, "%")
        e = parse_expression("'a' || 'b' || c")
        self.assertEqual(e.op, "||")
        self.assertEqual(e.left.op, "||")

    def test_concat_binds_looser_than_plus(self):
        e = parse_expression("1 + 2 || 3")
        self.assertEqual(e.op, "||")
        self.assertEqual(e.left.op, "+")

    def test_comparisons(self):
        for op in ("=", "<>", "<", "<=", ">", ">="):
            e = parse_expression(f"a {op} 1")
            self.assertEqual(e, A.BinaryOp(op, A.Column("a"), A.Literal(1)))

    def test_not_equal_alias(self):
        self.assertEqual(parse_expression("a != b").op, "<>")

    def test_comparison_lower_than_arithmetic(self):
        e = parse_expression("a + 1 > b * 2")
        self.assertEqual(e.op, ">")
        self.assertEqual(e.left.op, "+")
        self.assertEqual(e.right.op, "*")

    def test_unary_minus(self):
        self.assertEqual(parse_expression("-5"), A.Literal(-5))
        self.assertEqual(parse_expression("-a"), A.UnaryOp("-", A.Column("a")))
        self.assertEqual(parse_expression("+a"), A.UnaryOp("+", A.Column("a")))

    def test_unary_binds_tight(self):
        e = parse_expression("-a * b")
        self.assertEqual(e.op, "*")
        self.assertEqual(e.left, A.UnaryOp("-", A.Column("a")))
        e = parse_expression("2 - -3")
        self.assertEqual(e, A.BinaryOp("-", A.Literal(2), A.Literal(-3)))

    def test_roundtrip(self):
        for src in ("a % 2 = 0", "-x + 1 >= y", "a || b <> c"):
            self.assertEqual(parse_expression(to_sql(parse_expression(src))), parse_expression(src))

    def test_dangling_operator(self):
        with self.assertRaises(ParseError):
            parse_expression("a >=")


if __name__ == "__main__":
    unittest.main()
