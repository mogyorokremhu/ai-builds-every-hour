"""Phase 208: list-sixty-sixth, list-sum-fifty-third-powers, list-count/sum-multiples-of-fifty-one, list-product-multiples-of-fifty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase208(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-sixth '(" + " ".join(str(i) for i in range(1, 70)) + "))", 66)
        self.check("(list-sixty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-third-powers '(1 2 3))", 1 + 2**53 + 3**53)
        self.check("(list-sum-fifty-third-powers '())", 0)
        self.check("(list-sum-fifty-third-powers '(-2))", -(2**53))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-one '(51 52 102 153 99))", 3)
        self.check("(list-count-multiples-of-fifty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-one '(51 52 102 153 99))", 306)
        self.check("(list-sum-multiples-of-fifty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty '(50 51 100))", 5000)
        self.check("(list-product-multiples-of-fifty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
