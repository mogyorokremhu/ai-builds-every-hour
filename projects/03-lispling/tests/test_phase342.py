"""Phase 342: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase342(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundredth '(" + " ".join(str(i) for i in range(1, 202)) + "))", 200)
        self.check("(list-two-hundredth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-seventh-powers '(1 2 -3))", 1 + 2**187 - 3**187)
        self.check("(list-sum-hundred-eighty-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-five '(185 186 370 555 184))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-five '(185 186 370 555 184))", 1110)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-four '(184 185 368))", 184 * 368)
        self.check("(list-product-multiples-of-hundred-eighty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
