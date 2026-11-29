"""Phase 227: list-eighty-fifth, list-sum-seventy-second-powers, list-count/sum-multiples-of-seventy, list-product-multiples-of-sixty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase227(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-fifth '(" + " ".join(str(i) for i in range(1, 87)) + "))", 85)
        self.check("(list-eighty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-second-powers '(1 2 3))", 1 + 2**72 + 3**72)
        self.check("(list-sum-seventy-second-powers '())", 0)
        self.check("(list-sum-seventy-second-powers '(-2))", 2**72)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy '(70 71 140 210 99))", 3)
        self.check("(list-count-multiples-of-seventy '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy '(70 71 140 210 99))", 420)
        self.check("(list-sum-multiples-of-seventy '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-nine '(69 70 138))", 9522)
        self.check("(list-product-multiples-of-sixty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
