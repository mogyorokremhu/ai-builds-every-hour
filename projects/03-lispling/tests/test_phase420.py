"""Phase 420: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase420(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-eighth '(" + " ".join(str(i) for i in range(1, 279)) + "))", 278)
        self.check("(list-two-hundred-seventy-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-fifth-powers '(1 -1 2))", 2**265)
        self.check("(list-sum-two-hundred-sixty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-third '(263 526 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-third '(263 526 100))", 789)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-second '(262 524 5))", 262 * 524)
        self.check("(list-product-multiples-of-two-hundred-sixty-second '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
