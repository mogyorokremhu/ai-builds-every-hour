"""Phase 211: list-sixty-ninth, list-sum-fifty-sixth-powers, list-count/sum-multiples-of-fifty-four, list-product-multiples-of-fifty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase211(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-ninth '(" + " ".join(str(i) for i in range(1, 71)) + "))", 69)
        self.check("(list-sixty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-sixth-powers '(1 2 3))", 1 + 2**56 + 3**56)
        self.check("(list-sum-fifty-sixth-powers '())", 0)
        self.check("(list-sum-fifty-sixth-powers '(-2))", 2**56)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-four '(54 55 108 162 99))", 3)
        self.check("(list-count-multiples-of-fifty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-four '(54 55 108 162 99))", 324)
        self.check("(list-sum-multiples-of-fifty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-three '(53 54 106))", 5618)
        self.check("(list-product-multiples-of-fifty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
