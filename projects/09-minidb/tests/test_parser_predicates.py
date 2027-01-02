import unittest

from minidb import ast as A
from minidb.parser import parse_expression
from minidb.printer import to_sql
from minidb.stream import ParseError

a, b = A.Column("a"), A.Column("b")


class PredicateTests(unittest.TestCase):
    def test_is_null(self):
        self.assertEqual(parse_expression("a IS NULL"), A.IsNull(a, False))
        self.assertEqual(parse_expression("a IS NOT NULL"), A.IsNull(a, True))

    def test_between(self):
        e = parse_expression("a BETWEEN 1 AND 5")
        self.assertEqual(e, A.Between(a, A.Literal(1), A.Literal(5), False))
        self.assertTrue(parse_expression("a NOT BETWEEN 1 AND 5").negated)

    def test_between_and_does_not_swallow_logic(self):
        e = parse_expression("a BETWEEN 1 AND 5 AND b")
        self.assertEqual(e.op, "AND")
        self.assertIsInstance(e.left, A.Between)

    def test_between_arithmetic_bounds(self):
        e = parse_expression("a BETWEEN 1 + 1 AND b * 2")
        self.assertEqual(e.low.op, "+")
        self.assertEqual(e.high.op, "*")

    def test_in_list(self):
        e = parse_expression("a IN (1, 2, 3)")
        self.assertEqual(e, A.InList(a, (A.Literal(1), A.Literal(2), A.Literal(3)), False))
        self.assertTrue(parse_expression("a NOT IN (1)").negated)

    def test_in_requires_parens(self):
        with self.assertRaises(ParseError):
            parse_expression("a IN 1")

    def test_like(self):
        self.assertEqual(parse_expression("a LIKE 'x%'"), A.BinaryOp("LIKE", a, A.Literal("x%")))
        self.assertEqual(parse_expression("a NOT LIKE 'x%'"),
                         A.UnaryOp("NOT", A.BinaryOp("LIKE", a, A.Literal("x%"))))

    def test_combined_with_or(self):
        e = parse_expression("a IS NULL OR b IN (1)")
        self.assertEqual(e.op, "OR")

    def test_is_without_null_errors(self):
        with self.assertRaises(ParseError):
            parse_expression("a IS 5")

    def test_round_trip(self):
        for src in ["a IS NULL", "a IS NOT NULL", "a BETWEEN 1 AND 2", "a NOT IN (1, 2)",
                    "a LIKE 'x%' AND b IS NULL"]:
            e = parse_expression(src)
            self.assertEqual(parse_expression(to_sql(e)), e)


if __name__ == "__main__":
    unittest.main()
