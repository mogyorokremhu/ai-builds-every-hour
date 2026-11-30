"""Phase 258: list-hundred-sixteenth, list-sum-hundred-third-powers, list-count/sum-multiples-of-hundred-one, list-product-multiples-of-hundred."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase258(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 116)
        self.check("(list-hundred-sixteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-third-powers '(1 2 3))", 1 + 2**103 + 3**103)
        self.check("(list-sum-hundred-third-powers '())", 0)
        self.check("(list-sum-hundred-third-powers '(-2))", -(2**103))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-one '(101 102 202 303 100))", 3)
        self.check("(list-count-multiples-of-hundred-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-one '(101 102 202 303 100))", 606)
        self.check("(list-sum-multiples-of-hundred-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred '(100 101 200))", 20000)
        self.check("(list-product-multiples-of-hundred '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
