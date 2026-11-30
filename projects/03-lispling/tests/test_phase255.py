"""Phase 255: list-hundred-thirteenth, list-sum-hundredth-powers, list-count/sum-multiples-of-ninety-eight, list-product-multiples-of-ninety-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase255(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 113)
        self.check("(list-hundred-thirteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundredth-powers '(1 2 3))", 1 + 2**100 + 3**100)
        self.check("(list-sum-hundredth-powers '())", 0)
        self.check("(list-sum-hundredth-powers '(-2))", 2**100)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-eight '(98 99 196 294 100))", 3)
        self.check("(list-count-multiples-of-ninety-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-eight '(98 99 196 294 100))", 588)
        self.check("(list-sum-multiples-of-ninety-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-seven '(97 98 194))", 97 * 194)
        self.check("(list-product-multiples-of-ninety-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
