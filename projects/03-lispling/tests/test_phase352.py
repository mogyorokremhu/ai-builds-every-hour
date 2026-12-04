"""Phase 352: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase352(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-tenth '(" + " ".join(str(i) for i in range(1, 212)) + "))", 210)
        self.check("(list-two-hundred-tenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-seventh-powers '(1 2 -3))", 1 + 2**197 - 3**197)
        self.check("(list-sum-hundred-ninety-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-five '(195 196 390 585 194))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-five '(195 196 390 585 194))", 1170)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-four '(194 195 388))", 194 * 388)
        self.check("(list-product-multiples-of-hundred-ninety-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
