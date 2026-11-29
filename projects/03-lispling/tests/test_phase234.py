"""Phase 234: list-ninety-second, list-sum-seventy-ninth-powers, list-count/sum-multiples-of-seventy-seven, list-product-multiples-of-seventy-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase234(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-second '(" + " ".join(str(i) for i in range(1, 94)) + "))", 92)
        self.check("(list-ninety-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-ninth-powers '(1 2 3))", 1 + 2**79 + 3**79)
        self.check("(list-sum-seventy-ninth-powers '())", 0)
        self.check("(list-sum-seventy-ninth-powers '(-2))", -(2**79))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-seven '(77 78 154 231 99))", 3)
        self.check("(list-count-multiples-of-seventy-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-seven '(77 78 154 231 99))", 462)
        self.check("(list-sum-multiples-of-seventy-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-six '(76 77 152))", 11552)
        self.check("(list-product-multiples-of-seventy-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
