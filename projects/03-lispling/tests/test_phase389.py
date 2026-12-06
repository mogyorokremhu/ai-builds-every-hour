"""Phase 389: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase389(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-seventh '(" + " ".join(str(i) for i in range(1, 248)) + "))", 247)
        self.check("(list-two-hundred-forty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-fourth-powers '(1 -1 2))", 2 + 2**234)
        self.check("(list-sum-two-hundred-thirty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-two '(232 464 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-two '(232 464 100))", 696)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-one '(231 462 5))", 231 * 462)
        self.check("(list-product-multiples-of-two-hundred-thirty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
