"""Phase 236: list-ninety-fourth, list-sum-eighty-first-powers, list-count/sum-multiples-of-seventy-nine, list-product-multiples-of-seventy-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase236(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-fourth '(" + " ".join(str(i) for i in range(1, 96)) + "))", 94)
        self.check("(list-ninety-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-first-powers '(1 2 3))", 1 + 2**81 + 3**81)
        self.check("(list-sum-eighty-first-powers '())", 0)
        self.check("(list-sum-eighty-first-powers '(-2))", -(2**81))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-nine '(79 80 158 237 99))", 3)
        self.check("(list-count-multiples-of-seventy-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-nine '(79 80 158 237 99))", 474)
        self.check("(list-sum-multiples-of-seventy-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-eight '(78 79 156))", 12168)
        self.check("(list-product-multiples-of-seventy-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
