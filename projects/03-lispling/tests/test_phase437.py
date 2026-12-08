"""Phase 437: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase437(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninety-fifth '(" + " ".join(str(i) for i in range(1, 296)) + "))", 295)
        self.check("(list-two-hundred-ninety-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eighty-second-powers '(1 -1 2))", 1 + 1 + 2**282)
        self.check("(list-sum-two-hundred-eighty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-eightieth '(280 560 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-eightieth '(280 560 100))", 840)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-ninth '(279 558 5))", 279 * 558)
        self.check("(list-product-multiples-of-two-hundred-seventy-ninth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
