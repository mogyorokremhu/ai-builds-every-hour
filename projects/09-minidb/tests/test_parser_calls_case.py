import unittest

from minidb import ast as A
from minidb.parser import parse_expression
from minidb.printer import to_sql
from minidb.stream import ParseError


class CallTests(unittest.TestCase):
    def test_no_args(self):
        self.assertEqual(parse_expression("now()"), A.FunctionCall("now", ()))

    def test_args(self):
        e = parse_expression("coalesce(a, 0)")
        self.assertEqual(e, A.FunctionCall("coalesce", (A.Column("a"), A.Literal(0))))

    def test_count_star_and_distinct(self):
        self.assertEqual(parse_expression("count(*)").args, (A.Star(),))
        e = parse_expression("count(DISTINCT a)")
        self.assertTrue(e.distinct)

    def test_nested_in_arithmetic(self):
        e = parse_expression("abs(a - 1) * 2")
        self.assertEqual(e.op, "*")
        self.assertIsInstance(e.left, A.FunctionCall)

    def test_unclosed_call(self):
        with self.assertRaises(ParseError):
            parse_expression("max(a, ")


class CaseTests(unittest.TestCase):
    def test_searched(self):
        e = parse_expression("CASE WHEN a > 1 THEN 'x' ELSE 'y' END")
        self.assertIsInstance(e, A.Case)
        self.assertEqual(len(e.whens), 1)
        self.assertEqual(e.else_, A.Literal("y"))

    def test_simple_form_desugars(self):
        e = parse_expression("CASE a WHEN 1 THEN 'one' WHEN 2 THEN 'two' END")
        self.assertEqual(e.whens[0][0], A.BinaryOp("=", A.Column("a"), A.Literal(1)))
        self.assertIsNone(e.else_)

    def test_requires_when_and_end(self):
        with self.assertRaises(ParseError):
            parse_expression("CASE END")
        with self.assertRaises(ParseError):
            parse_expression("CASE WHEN a THEN 1")

    def test_roundtrip(self):
        for src in ["CASE WHEN a > 1 THEN 'x' ELSE 'y' END", "COUNT(*)", "MAX(a, b) + 1"]:
            self.assertEqual(to_sql(parse_expression(src)), src)


if __name__ == "__main__":
    unittest.main()
