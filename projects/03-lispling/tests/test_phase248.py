"""Phase 248: list-hundred-sixth, list-sum-ninety-third-powers, list-count/sum-multiples-of-ninety-one, list-product-multiples-of-ninety."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase248(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixth '(" + " ".join(str(i) for i in range(1, 108)) + "))", 106)
        self.check("(list-hundred-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-third-powers '(1 2 3))", 1 + 2**93 + 3**93)
        self.check("(list-sum-ninety-third-powers '())", 0)
        self.check("(list-sum-ninety-third-powers '(-2))", -(2**93))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-one '(91 92 182 273 99))", 3)
        self.check("(list-count-multiples-of-ninety-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-one '(91 92 182 273 99))", 546)
        self.check("(list-sum-multiples-of-ninety-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety '(90 91 180))", 90 * 180)
        self.check("(list-product-multiples-of-ninety '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
