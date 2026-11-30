"""Phase 242: list-hundredth, list-sum-eighty-seventh-powers, list-count/sum-multiples-of-eighty-five, list-product-multiples-of-eighty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase242(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundredth '(" + " ".join(str(i) for i in range(1, 102)) + "))", 100)
        self.check("(list-hundredth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-seventh-powers '(1 2 3))", 1 + 2**87 + 3**87)
        self.check("(list-sum-eighty-seventh-powers '())", 0)
        self.check("(list-sum-eighty-seventh-powers '(-2))", -(2**87))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-five '(85 86 170 255 99))", 3)
        self.check("(list-count-multiples-of-eighty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-five '(85 86 170 255 99))", 510)
        self.check("(list-sum-multiples-of-eighty-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-four '(84 85 168))", 84 * 168)
        self.check("(list-product-multiples-of-eighty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
