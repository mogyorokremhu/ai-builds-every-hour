"""Phase 256: list-hundred-fourteenth, list-sum-hundred-first-powers, list-count/sum-multiples-of-ninety-nine, list-product-multiples-of-ninety-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase256(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fourteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 114)
        self.check("(list-hundred-fourteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-first-powers '(1 2 3))", 1 + 2**101 + 3**101)
        self.check("(list-sum-hundred-first-powers '())", 0)
        self.check("(list-sum-hundred-first-powers '(-2))", -(2**101))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-nine '(99 100 198 297 101))", 3)
        self.check("(list-count-multiples-of-ninety-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-nine '(99 100 198 297 101))", 594)
        self.check("(list-sum-multiples-of-ninety-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-eight '(98 99 196))", 98 * 196)
        self.check("(list-product-multiples-of-ninety-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
