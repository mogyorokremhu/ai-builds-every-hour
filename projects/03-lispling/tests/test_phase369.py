"""Phase 369: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase369(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-seventh '(" + " ".join(str(i) for i in range(1, 229)) + "))", 227)
        self.check("(list-two-hundred-twenty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fourteenth-powers '(1 2 -3))", 1 + 2**214 + 3**214)
        self.check("(list-sum-two-hundred-fourteenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twelve '(211 212 424 636 210))", 3)
        self.check("(list-count-multiples-of-two-hundred-twelve '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twelve '(211 212 424 636 210))", 1272)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-eleven '(210 211 422))", 211 * 422)
        self.check("(list-product-multiples-of-two-hundred-eleven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
