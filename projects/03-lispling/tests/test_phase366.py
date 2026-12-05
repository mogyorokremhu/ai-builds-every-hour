"""Phase 366: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase366(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-fourth '(" + " ".join(str(i) for i in range(1, 226)) + "))", 224)
        self.check("(list-two-hundred-twenty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eleventh-powers '(1 2 -3))", 1 + 2**211 - 3**211)
        self.check("(list-sum-two-hundred-eleventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-nine '(209 210 418 627 208))", 3)
        self.check("(list-count-multiples-of-two-hundred-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-nine '(209 210 418 627 208))", 1254)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-eight '(208 209 416))", 208 * 416)
        self.check("(list-product-multiples-of-two-hundred-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
