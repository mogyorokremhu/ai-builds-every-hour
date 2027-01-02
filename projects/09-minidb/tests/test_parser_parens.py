import unittest

from minidb import ast as A
from minidb.parser import parse_expression, parse_expression_pretty
from minidb.printer import to_sql
from minidb.stream import ParseError


class ParenTests(unittest.TestCase):
    def test_overrides_precedence(self):
        e = parse_expression("(1 + 2) * 3")
        self.assertEqual(e.op, "*")
        self.assertEqual(e.left.op, "+")

    def test_nested_and_logic(self):
        e = parse_expression("a = 1 AND (b = 2 OR c = 3)")
        self.assertEqual(e.op, "AND")
        self.assertEqual(e.right.op, "OR")

    def test_redundant_parens_vanish(self):
        self.assertEqual(parse_expression("((a))"), A.Column("a"))

    def test_in_function_and_case(self):
        e = parse_expression("abs((a - b) * 2)")
        self.assertIsInstance(e, A.FunctionCall)

    def test_round_trip_keeps_needed_parens(self):
        self.assertEqual(to_sql(parse_expression("(1 + 2) * 3")), "(1 + 2) * 3")


class ErrorTests(unittest.TestCase):
    def test_unclosed(self):
        with self.assertRaises(ParseError) as c:
            parse_expression("(1 + 2")
        self.assertIn("opened at line 1, column 1", str(c.exception))

    def test_unmatched_close(self):
        with self.assertRaises(ParseError) as c:
            parse_expression("1 + 2)")
        self.assertIn("unmatched", str(c.exception))

    def test_empty_parens(self):
        with self.assertRaises(ParseError):
            parse_expression("()")

    def test_trailing_operator(self):
        with self.assertRaises(ParseError):
            parse_expression("1 +")

    def test_pretty_has_caret(self):
        with self.assertRaises(ValueError) as c:
            parse_expression_pretty("1 + * 2")
        self.assertIn("^", str(c.exception))
        self.assertIn("1 + * 2", str(c.exception))


if __name__ == "__main__":
    unittest.main()
