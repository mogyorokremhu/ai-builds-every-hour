"""Phase 368: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase368(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-sixth '(" + " ".join(str(i) for i in range(1, 228)) + "))", 226)
        self.check("(list-two-hundred-twenty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirteenth-powers '(1 2 -3))", 1 + 2**213 - 3**213)
        self.check("(list-sum-two-hundred-thirteenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-eleven '(210 211 422 633 209))", 3)
        self.check("(list-count-multiples-of-two-hundred-eleven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-eleven '(210 211 422 633 209))", 1266)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-ten '(209 210 420))", 210 * 420)
        self.check("(list-product-multiples-of-two-hundred-ten '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
