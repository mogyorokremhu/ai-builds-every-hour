"""Phase 275: list-hundred-thirty-third, list-sum-hundred-twentieth-powers, list-count/sum-multiples-of-hundred-eighteen, list-product-multiples-of-hundred-seventeen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase275(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-third '(" + " ".join(str(i) for i in range(1, 140)) + "))", 133)
        self.check("(list-hundred-thirty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twentieth-powers '(1 2 3))", 1 + 2**120 + 3**120)
        self.check("(list-sum-hundred-twentieth-powers '())", 0)
        self.check("(list-sum-hundred-twentieth-powers '(-2))", 2**120)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighteen '(118 119 236 354 117))", 3)
        self.check("(list-count-multiples-of-hundred-eighteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighteen '(118 119 236 354 117))", 708)
        self.check("(list-sum-multiples-of-hundred-eighteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventeen '(117 118 234))", 117 * 234)
        self.check("(list-product-multiples-of-hundred-seventeen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
