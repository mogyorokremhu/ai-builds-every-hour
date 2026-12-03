"""Phase 315: list-hundred-seventy-third, list-sum-hundred-sixtieth-powers, list-count/sum-multiples-of-hundred-fifty-eight, list-product-multiples-of-hundred-fifty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase315(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-third '(" + " ".join(str(i) for i in range(1, 175)) + "))", 173)
        self.check("(list-hundred-seventy-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixtieth-powers '(1 2 -3))", 1 + 2**160 + 3**160)
        self.check("(list-sum-hundred-sixtieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-eight '(158 159 316 474 157))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-eight '(158 159 316 474 157))", 948)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-seven '(157 158 314))", 157 * 314)
        self.check("(list-product-multiples-of-hundred-fifty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
