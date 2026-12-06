"""Phase 387: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase387(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-fifth '(" + " ".join(str(i) for i in range(1, 246)) + "))", 245)
        self.check("(list-two-hundred-forty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-second-powers '(1 -1 2))", 2 + 2**232)
        self.check("(list-sum-two-hundred-thirty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty '(230 460 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty '(230 460 100))", 690)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-nine '(229 458 5))", 229 * 458)
        self.check("(list-product-multiples-of-two-hundred-twenty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
