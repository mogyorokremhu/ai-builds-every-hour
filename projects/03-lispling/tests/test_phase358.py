"""Phase 358: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase358(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixteenth '(" + " ".join(str(i) for i in range(1, 218)) + "))", 216)
        self.check("(list-two-hundred-sixteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-third-powers '(1 2 -3))", 1 + 2**203 - 3**203)
        self.check("(list-sum-two-hundred-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-one '(201 202 402 603 200))", 3)
        self.check("(list-count-multiples-of-two-hundred-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-one '(201 202 402 603 200))", 1206)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred '(200 201 400))", 200 * 400)
        self.check("(list-product-multiples-of-two-hundred '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
