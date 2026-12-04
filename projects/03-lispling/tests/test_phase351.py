"""Phase 351: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase351(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninth '(" + " ".join(str(i) for i in range(1, 211)) + "))", 209)
        self.check("(list-two-hundred-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-sixth-powers '(1 2 -3))", 1 + 2**196 + 3**196)
        self.check("(list-sum-hundred-ninety-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-four '(194 195 388 582 193))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-four '(194 195 388 582 193))", 1164)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-three '(193 194 386))", 193 * 386)
        self.check("(list-product-multiples-of-hundred-ninety-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
