"""Phase 348: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase348(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixth '(" + " ".join(str(i) for i in range(1, 208)) + "))", 206)
        self.check("(list-two-hundred-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-third-powers '(1 2 -3))", 1 + 2**193 - 3**193)
        self.check("(list-sum-hundred-ninety-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-one '(191 192 382 573 190))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-one '(191 192 382 573 190))", 1146)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety '(190 191 380))", 190 * 380)
        self.check("(list-product-multiples-of-hundred-ninety '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
