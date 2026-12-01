"""Phase 278: list-hundred-thirty-sixth, list-sum-hundred-twenty-third-powers, list-count/sum-multiples-of-hundred-twenty-one, list-product-multiples-of-hundred-twenty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase278(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-sixth '(" + " ".join(str(i) for i in range(1, 141)) + "))", 136)
        self.check("(list-hundred-thirty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-third-powers '(1 2 3))", 1 + 2**123 + 3**123)
        self.check("(list-sum-hundred-twenty-third-powers '())", 0)
        self.check("(list-sum-hundred-twenty-third-powers '(-2))", -2**123)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-one '(121 122 242 363 120))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-one '(121 122 242 363 120))", 726)
        self.check("(list-sum-multiples-of-hundred-twenty-one '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty '(119 120 240))", 120 * 240)
        self.check("(list-product-multiples-of-hundred-twenty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
