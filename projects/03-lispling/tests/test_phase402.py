"""Phase 402: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase402(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixtieth '(" + " ".join(str(i) for i in range(1, 261)) + "))", 260)
        self.check("(list-two-hundred-sixtieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-forty-seventh-powers '(1 -1 2))", -1 + 1 + 2**247)
        self.check("(list-sum-two-hundred-forty-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-five '(245 490 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-five '(245 490 100))", 735)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-four '(244 488 5))", 244 * 488)
        self.check("(list-product-multiples-of-two-hundred-forty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
