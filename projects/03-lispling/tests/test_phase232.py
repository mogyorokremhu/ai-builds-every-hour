"""Phase 232: list-ninetieth, list-sum-seventy-seventh-powers, list-count/sum-multiples-of-seventy-five, list-product-multiples-of-seventy-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase232(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninetieth '(" + " ".join(str(i) for i in range(1, 92)) + "))", 90)
        self.check("(list-ninetieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-seventh-powers '(1 2 3))", 1 + 2**77 + 3**77)
        self.check("(list-sum-seventy-seventh-powers '())", 0)
        self.check("(list-sum-seventy-seventh-powers '(-2))", -(2**77))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-five '(75 76 150 225 99))", 3)
        self.check("(list-count-multiples-of-seventy-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-five '(75 76 150 225 99))", 450)
        self.check("(list-sum-multiples-of-seventy-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-four '(74 75 148))", 10952)
        self.check("(list-product-multiples-of-seventy-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
