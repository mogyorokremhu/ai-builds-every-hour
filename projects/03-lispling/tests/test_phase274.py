"""Phase 274: list-hundred-thirty-second, list-sum-hundred-nineteenth-powers, list-count/sum-multiples-of-hundred-seventeen, list-product-multiples-of-hundred-sixteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase274(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-second '(" + " ".join(str(i) for i in range(1, 140)) + "))", 132)
        self.check("(list-hundred-thirty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-nineteenth-powers '(1 2 3))", 1 + 2**119 + 3**119)
        self.check("(list-sum-hundred-nineteenth-powers '())", 0)
        self.check("(list-sum-hundred-nineteenth-powers '(-2))", -2**119)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventeen '(117 118 234 351 116))", 3)
        self.check("(list-count-multiples-of-hundred-seventeen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventeen '(117 118 234 351 116))", 702)
        self.check("(list-sum-multiples-of-hundred-seventeen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixteen '(116 117 232))", 116 * 232)
        self.check("(list-product-multiples-of-hundred-sixteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
