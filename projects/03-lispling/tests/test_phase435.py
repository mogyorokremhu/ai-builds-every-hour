"""Phase 435: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase435(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninety-third '(" + " ".join(str(i) for i in range(1, 294)) + "))", 293)
        self.check("(list-two-hundred-ninety-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eightieth-powers '(1 -1 2))", 1 + 1 + 2**280)
        self.check("(list-sum-two-hundred-eightieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-eighth '(278 556 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-eighth '(278 556 100))", 834)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-seventh '(277 554 5))", 277 * 554)
        self.check("(list-product-multiples-of-two-hundred-seventy-seventh '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
