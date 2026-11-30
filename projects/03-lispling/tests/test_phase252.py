"""Phase 252: list-hundred-tenth, list-sum-ninety-seventh-powers, list-count/sum-multiples-of-ninety-five, list-product-multiples-of-ninety-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase252(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-tenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 110)
        self.check("(list-hundred-tenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-seventh-powers '(1 2 3))", 1 + 2**97 + 3**97)
        self.check("(list-sum-ninety-seventh-powers '())", 0)
        self.check("(list-sum-ninety-seventh-powers '(-2))", -(2**97))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-five '(95 96 190 285 99))", 3)
        self.check("(list-count-multiples-of-ninety-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-five '(95 96 190 285 99))", 570)
        self.check("(list-sum-multiples-of-ninety-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-four '(94 95 188))", 94 * 188)
        self.check("(list-product-multiples-of-ninety-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
