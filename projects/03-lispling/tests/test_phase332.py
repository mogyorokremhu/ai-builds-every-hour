"""Phase 332: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase332(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninetieth '(" + " ".join(str(i) for i in range(1, 192)) + "))", 190)
        self.check("(list-hundred-ninetieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-seventh-powers '(1 2 -3))", 1 + 2**177 - 3**177)
        self.check("(list-sum-hundred-seventy-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-five '(175 176 350 525 174))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-five '(175 176 350 525 174))", 1050)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-four '(174 175 348))", 174 * 348)
        self.check("(list-product-multiples-of-hundred-seventy-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
