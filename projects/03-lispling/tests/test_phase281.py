"""Phase 281: list-hundred-thirty-ninth, list-sum-hundred-twenty-sixth-powers, list-count/sum-multiples-of-hundred-twenty-four, list-product-multiples-of-hundred-twenty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase281(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-ninth '(" + " ".join(str(i) for i in range(1, 142)) + "))", 139)
        self.check("(list-hundred-thirty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-sixth-powers '(1 2 3))", 1 + 2**126 + 3**126)
        self.check("(list-sum-hundred-twenty-sixth-powers '())", 0)
        self.check("(list-sum-hundred-twenty-sixth-powers '(-2))", 2**126)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-four '(124 125 248 372 123))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-four '(124 125 248 372 123))", 744)
        self.check("(list-sum-multiples-of-hundred-twenty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-three '(123 124 246))", 123 * 246)
        self.check("(list-product-multiples-of-hundred-twenty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
