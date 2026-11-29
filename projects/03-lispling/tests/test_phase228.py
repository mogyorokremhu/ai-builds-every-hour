"""Phase 228: list-eighty-sixth, list-sum-seventy-third-powers, list-count/sum-multiples-of-seventy-one, list-product-multiples-of-seventy."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase228(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-sixth '(" + " ".join(str(i) for i in range(1, 88)) + "))", 86)
        self.check("(list-eighty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-third-powers '(1 2 3))", 1 + 2**73 + 3**73)
        self.check("(list-sum-seventy-third-powers '())", 0)
        self.check("(list-sum-seventy-third-powers '(-2))", -(2**73))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-one '(71 72 142 213 99))", 3)
        self.check("(list-count-multiples-of-seventy-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-one '(71 72 142 213 99))", 426)
        self.check("(list-sum-multiples-of-seventy-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy '(70 71 140))", 9800)
        self.check("(list-product-multiples-of-seventy '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
