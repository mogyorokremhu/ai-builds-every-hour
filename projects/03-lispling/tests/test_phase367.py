"""Phase 367: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase367(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-fifth '(" + " ".join(str(i) for i in range(1, 227)) + "))", 225)
        self.check("(list-two-hundred-twenty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twelfth-powers '(1 2 -3))", 1 + 2**212 + 3**212)
        self.check("(list-sum-two-hundred-twelfth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-ten '(209 210 420 630 208))", 3)
        self.check("(list-count-multiples-of-two-hundred-ten '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-ten '(209 210 420 630 208))", 1260)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-nine '(208 209 418))", 209 * 418)
        self.check("(list-product-multiples-of-two-hundred-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
