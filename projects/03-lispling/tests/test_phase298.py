"""Phase 298: list-hundred-fifty-sixth, list-sum-hundred-forty-third-powers, list-count/sum-multiples-of-hundred-forty-one, list-product-multiples-of-hundred-forty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase298(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-sixth '(" + " ".join(str(i) for i in range(1, 158)) + "))", 156)
        self.check("(list-hundred-fifty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-third-powers '(1 2 3))", 1 + 2**143 + 3**143)
        self.check("(list-sum-hundred-forty-third-powers '())", 0)
        self.check("(list-sum-hundred-forty-third-powers '(-2))", -(2**143))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-one '(141 142 282 423 140))", 3)
        self.check("(list-count-multiples-of-hundred-forty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-one '(141 142 282 423 140))", 846)
        self.check("(list-sum-multiples-of-hundred-forty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty '(140 141 280))", 140 * 280)
        self.check("(list-product-multiples-of-hundred-forty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
