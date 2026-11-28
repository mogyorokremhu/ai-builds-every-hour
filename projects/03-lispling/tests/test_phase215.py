"""Phase 215: list-seventy-third, list-sum-sixtieth-powers, list-count/sum-multiples-of-fifty-eight, list-product-multiples-of-fifty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase215(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-third '(" + " ".join(str(i) for i in range(1, 75)) + "))", 73)
        self.check("(list-seventy-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixtieth-powers '(1 2 3))", 1 + 2**60 + 3**60)
        self.check("(list-sum-sixtieth-powers '())", 0)
        self.check("(list-sum-sixtieth-powers '(-2))", 2**60)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-eight '(58 59 116 174 99))", 3)
        self.check("(list-count-multiples-of-fifty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-eight '(58 59 116 174 99))", 348)
        self.check("(list-sum-multiples-of-fifty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-seven '(57 58 114))", 6498)
        self.check("(list-product-multiples-of-fifty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
