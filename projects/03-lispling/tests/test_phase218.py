"""Phase 218: list-seventy-sixth, list-sum-sixty-third-powers, list-count/sum-multiples-of-sixty-one, list-product-multiples-of-sixty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase218(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-sixth '(" + " ".join(str(i) for i in range(1, 78)) + "))", 76)
        self.check("(list-seventy-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-third-powers '(1 2 3))", 1 + 2**63 + 3**63)
        self.check("(list-sum-sixty-third-powers '())", 0)
        self.check("(list-sum-sixty-third-powers '(-2))", -(2**63))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-one '(61 62 122 183 99))", 3)
        self.check("(list-count-multiples-of-sixty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-one '(61 62 122 183 99))", 366)
        self.check("(list-sum-multiples-of-sixty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty '(60 61 120))", 7200)
        self.check("(list-product-multiples-of-sixty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
