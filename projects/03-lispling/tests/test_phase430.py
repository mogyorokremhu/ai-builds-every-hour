"""Phase 430: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase430(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-eighth '(" + " ".join(str(i) for i in range(1, 289)) + "))", 288)
        self.check("(list-two-hundred-eighty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-fifth-powers '(1 -1 2))", 1 - 1 + 2**275)
        self.check("(list-sum-two-hundred-seventy-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-third '(273 546 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-third '(273 546 100))", 819)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-second '(272 544 5))", 272 * 544)
        self.check("(list-product-multiples-of-two-hundred-seventy-second '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
