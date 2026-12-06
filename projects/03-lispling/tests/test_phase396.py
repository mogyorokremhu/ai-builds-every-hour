"""Phase 396: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase396(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-fourth '(" + " ".join(str(i) for i in range(1, 255)) + "))", 254)
        self.check("(list-two-hundred-fifty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-forty-first-powers '(1 -1 2))", 2**241)
        self.check("(list-sum-two-hundred-forty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-nine '(239 478 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-nine '(239 478 100))", 717)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-eight '(238 476 5))", 238 * 476)
        self.check("(list-product-multiples-of-two-hundred-thirty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
