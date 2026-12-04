"""Phase 347: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase347(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifth '(" + " ".join(str(i) for i in range(1, 207)) + "))", 205)
        self.check("(list-two-hundred-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-second-powers '(1 2 -3))", 1 + 2**192 + 3**192)
        self.check("(list-sum-hundred-ninety-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety '(190 191 380 570 189))", 3)
        self.check("(list-count-multiples-of-hundred-ninety '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety '(190 191 380 570 189))", 1140)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-nine '(189 190 378))", 189 * 378)
        self.check("(list-product-multiples-of-hundred-eighty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
