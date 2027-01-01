import unittest

from minidb import ast as A
from minidb.sexpr import first_difference, structural_equal, to_sexpr

EXPR = A.BinaryOp("+", A.Column("a"), A.Literal(1))
SEL = A.Select(items=(A.SelectItem(A.Star()),), table=A.TableRef("t"),
               where=A.BinaryOp("=", A.Column("x", "t"), A.Literal("it's")), limit=5)


class SexprTests(unittest.TestCase):
    def test_flat(self):
        self.assertEqual(to_sexpr(EXPR), '(BinaryOp "+" (Column "a") (Literal 1))')

    def test_omits_defaults(self):
        self.assertEqual(to_sexpr(A.Column("a")), '(Column "a")')
        self.assertEqual(to_sexpr(A.Star()), "(Star)")

    def test_literals(self):
        self.assertEqual(to_sexpr(A.Literal(None)), "(Literal null)")
        self.assertEqual(to_sexpr(A.Literal(True)), "(Literal true)")
        self.assertEqual(to_sexpr(A.Literal(False)), "(Literal false)")
        self.assertEqual(to_sexpr(A.Literal('a"b')), '(Literal "a\\"b")')

    def test_tuples(self):
        self.assertIn("(Literal 1) (Literal 2)", to_sexpr(A.InList(A.Column("a"), (A.Literal(1), A.Literal(2)))))

    def test_pretty_multiline(self):
        out = to_sexpr(SEL, indent=2)
        self.assertGreater(out.count("\n"), 2)
        self.assertEqual(out.replace("\n", " ").split()[0], "(Select")

    def test_equal(self):
        self.assertTrue(structural_equal(EXPR, A.BinaryOp("+", A.Column("a"), A.Literal(1))))

    def test_strict_literals(self):
        self.assertFalse(structural_equal(A.Literal(1), A.Literal(1.0)))
        self.assertFalse(structural_equal(A.Literal(1), A.Literal(True)))
        self.assertEqual(A.Literal(1), A.Literal(True))  # plain == is looser

    def test_different_types(self):
        self.assertFalse(structural_equal(A.Column("a"), A.Star()))

    def test_first_difference(self):
        other = A.BinaryOp("+", A.Column("a"), A.Literal(2))
        self.assertEqual(first_difference(EXPR, other), "$.right.value: 1 != 2")
        self.assertIsNone(first_difference(EXPR, EXPR))
        self.assertIn("length", first_difference(A.InList(A.Column("a"), (A.Literal(1),)),
                                                 A.InList(A.Column("a"), (A.Literal(1), A.Literal(2)))))


if __name__ == "__main__":
    unittest.main()
