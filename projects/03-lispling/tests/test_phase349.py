"""Phase 349: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase349(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventh '(" + " ".join(str(i) for i in range(1, 209)) + "))", 207)
        self.check("(list-two-hundred-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-fourth-powers '(1 2 -3))", 1 + 2**194 + 3**194)
        self.check("(list-sum-hundred-ninety-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-two '(192 193 384 576 191))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-two '(192 193 384 576 191))", 1152)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-one '(191 192 382))", 191 * 382)
        self.check("(list-product-multiples-of-hundred-ninety-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
