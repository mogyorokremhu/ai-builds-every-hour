"""Phase 288: list-hundred-forty-sixth, list-sum-hundred-thirty-third-powers, list-count/sum-multiples-of-hundred-thirty-one, list-product-multiples-of-hundred-thirty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase288(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-sixth '(" + " ".join(str(i) for i in range(1, 149)) + "))", 146)
        self.check("(list-hundred-forty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-third-powers '(1 2 3))", 1 + 2**133 + 3**133)
        self.check("(list-sum-hundred-thirty-third-powers '())", 0)
        self.check("(list-sum-hundred-thirty-third-powers '(-2))", -(2**133))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-one '(131 132 262 393 130))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-one '(131 132 262 393 130))", 786)
        self.check("(list-sum-multiples-of-hundred-thirty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty '(130 131 260))", 130 * 260)
        self.check("(list-product-multiples-of-hundred-thirty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
