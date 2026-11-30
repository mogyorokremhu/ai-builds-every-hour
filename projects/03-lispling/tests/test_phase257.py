"""Phase 257: list-hundred-fifteenth, list-sum-hundred-second-powers, list-count/sum-multiples-of-hundred, list-product-multiples-of-ninety-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase257(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 115)
        self.check("(list-hundred-fifteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-second-powers '(1 2 3))", 1 + 2**102 + 3**102)
        self.check("(list-sum-hundred-second-powers '())", 0)
        self.check("(list-sum-hundred-second-powers '(-2))", 2**102)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred '(100 101 200 300 99))", 3)
        self.check("(list-count-multiples-of-hundred '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred '(100 101 200 300 99))", 600)
        self.check("(list-sum-multiples-of-hundred '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-nine '(99 100 198))", 99 * 198)
        self.check("(list-product-multiples-of-ninety-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
