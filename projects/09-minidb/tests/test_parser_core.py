import unittest

from minidb import ast as A
from minidb.parser import PRECEDENCE, binding_power, parse_expression
from minidb.printer import to_sql
from minidb.stream import ParseError


class ParserCoreTests(unittest.TestCase):
    def test_atoms(self):
        self.assertEqual(parse_expression("42"), A.Literal(42))
        self.assertEqual(parse_expression("2.5"), A.Literal(2.5))
        self.assertEqual(parse_expression("'hi'"), A.Literal("hi"))
        self.assertEqual(parse_expression("NULL"), A.Literal(None))
        self.assertEqual(parse_expression("true"), A.Literal(True))

    def test_columns(self):
        self.assertEqual(parse_expression("a"), A.Column("a"))
        self.assertEqual(parse_expression("t.a"), A.Column("a", "t"))

    def test_precedence(self):
        e = parse_expression("1 + 2 * 3")
        self.assertEqual(e, A.BinaryOp("+", A.Literal(1), A.BinaryOp("*", A.Literal(2), A.Literal(3))))

    def test_left_associative(self):
        e = parse_expression("10 - 4 - 3")
        self.assertEqual(e, A.BinaryOp("-", A.BinaryOp("-", A.Literal(10), A.Literal(4)), A.Literal(3)))

    def test_mixed(self):
        e = parse_expression("a * b / c + d")
        self.assertEqual(to_sql(e), "a * b / c + d")
        self.assertIsInstance(e, A.BinaryOp)
        self.assertEqual(e.op, "+")

    def test_binding_power_table(self):
        self.assertLess(PRECEDENCE["OR"], PRECEDENCE["AND"])
        self.assertLess(PRECEDENCE["+"], PRECEDENCE["*"])
        self.assertEqual(binding_power("*"), (70, 71))

    def test_errors(self):
        with self.assertRaises(ParseError):
            parse_expression("1 +")
        with self.assertRaises(ParseError):
            parse_expression("")
        with self.assertRaises(ParseError) as cm:
            parse_expression("1 2")
        self.assertIn("after expression", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
