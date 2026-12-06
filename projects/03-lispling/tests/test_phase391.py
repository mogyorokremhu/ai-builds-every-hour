"""Phase 391: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase391(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-ninth '(" + " ".join(str(i) for i in range(1, 250)) + "))", 249)
        self.check("(list-two-hundred-forty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-sixth-powers '(1 -1 2))", 2 + 2**236)
        self.check("(list-sum-two-hundred-thirty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-four '(234 468 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-four '(234 468 100))", 702)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-three '(233 466 5))", 233 * 466)
        self.check("(list-product-multiples-of-two-hundred-thirty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
