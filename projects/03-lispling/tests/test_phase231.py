"""Phase 231: list-eighty-ninth, list-sum-seventy-sixth-powers, list-count/sum-multiples-of-seventy-four, list-product-multiples-of-seventy-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase231(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-ninth '(" + " ".join(str(i) for i in range(1, 91)) + "))", 89)
        self.check("(list-eighty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-sixth-powers '(1 2 3))", 1 + 2**76 + 3**76)
        self.check("(list-sum-seventy-sixth-powers '())", 0)
        self.check("(list-sum-seventy-sixth-powers '(-2))", 2**76)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-four '(74 75 148 222 99))", 3)
        self.check("(list-count-multiples-of-seventy-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-four '(74 75 148 222 99))", 444)
        self.check("(list-sum-multiples-of-seventy-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-three '(73 74 146))", 10658)
        self.check("(list-product-multiples-of-seventy-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
