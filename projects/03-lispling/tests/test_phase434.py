"""Phase 434: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase434(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninety-second '(" + " ".join(str(i) for i in range(1, 293)) + "))", 292)
        self.check("(list-two-hundred-ninety-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-ninth-powers '(1 -1 2))", 1 - 1 + 2**279)
        self.check("(list-sum-two-hundred-seventy-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-seventh '(277 554 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-seventh '(277 554 100))", 831)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-sixth '(276 552 5))", 276 * 552)
        self.check("(list-product-multiples-of-two-hundred-seventy-sixth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
