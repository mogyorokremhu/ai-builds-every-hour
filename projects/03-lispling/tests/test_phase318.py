"""Phase 318: list-hundred-seventy-sixth, list-sum-hundred-sixty-third-powers, list-count/sum-multiples-of-hundred-sixty-one, list-product-multiples-of-hundred-sixty."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase318(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-sixth '(" + " ".join(str(i) for i in range(1, 178)) + "))", 176)
        self.check("(list-hundred-seventy-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-third-powers '(1 2 -3))", 1 + 2**163 - 3**163)
        self.check("(list-sum-hundred-sixty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-one '(161 162 322 483 160))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-one '(161 162 322 483 160))", 966)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty '(160 161 320))", 160 * 320)
        self.check("(list-product-multiples-of-hundred-sixty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
