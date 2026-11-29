"""Phase 238: list-ninety-sixth, list-sum-eighty-third-powers, list-count/sum-multiples-of-eighty-one, list-product-multiples-of-eighty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase238(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-sixth '(" + " ".join(str(i) for i in range(1, 98)) + "))", 96)
        self.check("(list-ninety-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-third-powers '(1 2 3))", 1 + 2**83 + 3**83)
        self.check("(list-sum-eighty-third-powers '())", 0)
        self.check("(list-sum-eighty-third-powers '(-2))", -2**83)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-one '(81 82 162 243 99))", 3)
        self.check("(list-count-multiples-of-eighty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-one '(81 82 162 243 99))", 486)
        self.check("(list-sum-multiples-of-eighty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty '(80 81 160))", 80 * 160)
        self.check("(list-product-multiples-of-eighty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
