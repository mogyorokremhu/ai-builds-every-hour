"""Phase 355: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase355(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirteenth '(" + " ".join(str(i) for i in range(1, 215)) + "))", 213)
        self.check("(list-two-hundred-thirteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundredth-powers '(1 2 -3))", 1 + 2**200 + 3**200)
        self.check("(list-sum-two-hundredth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-eight '(198 199 396 594 197))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-eight '(198 199 396 594 197))", 1188)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-seven '(197 198 394))", 197 * 394)
        self.check("(list-product-multiples-of-hundred-ninety-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
