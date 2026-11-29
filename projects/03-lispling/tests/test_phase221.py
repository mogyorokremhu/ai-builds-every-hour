"""Phase 221: list-seventy-ninth, list-sum-sixty-sixth-powers, list-count/sum-multiples-of-sixty-four, list-product-multiples-of-sixty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase221(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-ninth '(" + " ".join(str(i) for i in range(1, 81)) + "))", 79)
        self.check("(list-seventy-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-sixth-powers '(1 2 3))", 1 + 2**66 + 3**66)
        self.check("(list-sum-sixty-sixth-powers '())", 0)
        self.check("(list-sum-sixty-sixth-powers '(-2))", 2**66)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-four '(64 65 128 192 99))", 3)
        self.check("(list-count-multiples-of-sixty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-four '(64 65 128 192 99))", 384)
        self.check("(list-sum-multiples-of-sixty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-three '(63 64 126))", 7938)
        self.check("(list-product-multiples-of-sixty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
