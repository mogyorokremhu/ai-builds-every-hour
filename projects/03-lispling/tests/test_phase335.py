"""Phase 335: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase335(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-third '(" + " ".join(str(i) for i in range(1, 195)) + "))", 193)
        self.check("(list-hundred-ninety-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eightieth-powers '(1 2 -3))", 1 + 2**180 + 3**180)
        self.check("(list-sum-hundred-eightieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-eight '(178 179 356 534 177))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-eight '(178 179 356 534 177))", 1068)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-seven '(177 178 354))", 177 * 354)
        self.check("(list-product-multiples-of-hundred-seventy-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
