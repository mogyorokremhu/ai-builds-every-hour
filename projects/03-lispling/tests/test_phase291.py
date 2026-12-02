"""Phase 291: list-hundred-forty-ninth, list-sum-hundred-thirty-sixth-powers, list-count/sum-multiples-of-hundred-thirty-four, list-product-multiples-of-hundred-thirty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase291(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-ninth '(" + " ".join(str(i) for i in range(1, 151)) + "))", 149)
        self.check("(list-hundred-forty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-sixth-powers '(1 2 3))", 1 + 2**136 + 3**136)
        self.check("(list-sum-hundred-thirty-sixth-powers '())", 0)
        self.check("(list-sum-hundred-thirty-sixth-powers '(-2))", 2**136)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-four '(134 135 268 402 133))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-four '(134 135 268 402 133))", 804)
        self.check("(list-sum-multiples-of-hundred-thirty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-three '(133 134 266))", 133 * 266)
        self.check("(list-product-multiples-of-hundred-thirty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
