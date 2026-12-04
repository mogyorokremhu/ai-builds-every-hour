"""Phase 336: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase336(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-fourth '(" + " ".join(str(i) for i in range(1, 196)) + "))", 194)
        self.check("(list-hundred-ninety-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-first-powers '(1 2 -3))", 1 + 2**181 - 3**181)
        self.check("(list-sum-hundred-eighty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-nine '(179 180 358 537 178))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-nine '(179 180 358 537 178))", 1074)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-eight '(178 179 356))", 178 * 356)
        self.check("(list-product-multiples-of-hundred-seventy-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
