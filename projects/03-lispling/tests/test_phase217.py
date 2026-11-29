"""Phase 217: list-seventy-fifth, list-sum-sixty-second-powers, list-count/sum-multiples-of-sixty, list-product-multiples-of-fifty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase217(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-fifth '(" + " ".join(str(i) for i in range(1, 77)) + "))", 75)
        self.check("(list-seventy-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-second-powers '(1 2 3))", 1 + 2**62 + 3**62)
        self.check("(list-sum-sixty-second-powers '())", 0)
        self.check("(list-sum-sixty-second-powers '(-2))", 2**62)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty '(60 61 120 180 99))", 3)
        self.check("(list-count-multiples-of-sixty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty '(60 61 120 180 99))", 360)
        self.check("(list-sum-multiples-of-sixty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-nine '(59 60 118))", 6962)
        self.check("(list-product-multiples-of-fifty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
