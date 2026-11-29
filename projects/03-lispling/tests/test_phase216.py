"""Phase 216: list-seventy-fourth, list-sum-sixty-first-powers, list-count/sum-multiples-of-fifty-nine, list-product-multiples-of-fifty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase216(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-fourth '(" + " ".join(str(i) for i in range(1, 76)) + "))", 74)
        self.check("(list-seventy-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-first-powers '(1 2 3))", 1 + 2**61 + 3**61)
        self.check("(list-sum-sixty-first-powers '())", 0)
        self.check("(list-sum-sixty-first-powers '(-2))", -(2**61))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-nine '(59 60 118 177 99))", 3)
        self.check("(list-count-multiples-of-fifty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-nine '(59 60 118 177 99))", 354)
        self.check("(list-sum-multiples-of-fifty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-eight '(58 59 116))", 6728)
        self.check("(list-product-multiples-of-fifty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
