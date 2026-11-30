"""Phase 241: list-ninety-ninth, list-sum-eighty-sixth-powers, list-count/sum-multiples-of-eighty-four, list-product-multiples-of-eighty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase241(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-ninth '(" + " ".join(str(i) for i in range(1, 101)) + "))", 99)
        self.check("(list-ninety-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-sixth-powers '(1 2 3))", 1 + 2**86 + 3**86)
        self.check("(list-sum-eighty-sixth-powers '())", 0)
        self.check("(list-sum-eighty-sixth-powers '(-2))", 2**86)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-four '(84 85 168 252 99))", 3)
        self.check("(list-count-multiples-of-eighty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-four '(84 85 168 252 99))", 504)
        self.check("(list-sum-multiples-of-eighty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-three '(83 84 166))", 83 * 166)
        self.check("(list-product-multiples-of-eighty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
