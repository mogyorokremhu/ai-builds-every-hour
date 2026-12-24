import unittest

from advent.scriptexpr import ParseError, parse_source, to_sexpr, Binary, Call


def s(src):
    return to_sexpr(parse_source(src))


class ExprTests(unittest.TestCase):
    def test_arith_precedence(self):
        self.assertEqual(s("1 + 2 * 3"), "(+ 1 (* 2 3))")
        self.assertEqual(s("(1 + 2) * 3"), "(* (+ 1 2) 3)")

    def test_left_assoc(self):
        self.assertEqual(s("10 - 4 - 3"), "(- (- 10 4) 3)")

    def test_logic_and_comparison(self):
        self.assertEqual(s("a or b and c"), "(or a (and b c))")
        self.assertEqual(s("x + 1 >= y * 2"), "(>= (+ x 1) (* y 2))")

    def test_not_looser_than_comparison(self):
        self.assertEqual(s("not x == 3"), "(not (== x 3))")
        self.assertEqual(s("not a and b"), "(and (not a) b)")

    def test_unary_minus(self):
        self.assertEqual(s("-x * 2"), "(* (- x) 2)")
        self.assertEqual(s("- -3"), "(- (- 3))")

    def test_builtins(self):
        e = parse_source("has lamp and flag door_open")
        self.assertIsInstance(e, Binary)
        self.assertEqual(s("random 6 + 1"), "(+ (random 6) 1)")
        self.assertIsInstance(parse_source("at cellar"), Call)

    def test_literals(self):
        self.assertEqual(s('"hi" == name'), "(== 'hi' name)")
        self.assertEqual(s("true and not false"), "(and true (not false))")

    def test_errors_have_positions(self):
        for src, frag in [("1 +", "expected an expression"), ("(1 + 2", "')'"),
                          ("has", "needs an argument"), ("1 2", "after expression")]:
            with self.assertRaises(ParseError) as cm:
                parse_source(src)
            self.assertIn(frag, cm.exception.message)
            self.assertEqual(cm.exception.line, 1)


if __name__ == "__main__":
    unittest.main()
