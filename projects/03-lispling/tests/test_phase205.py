"""Phase 205: list-sixty-third, list-sum-fiftieth-powers, list-count/sum-multiples-of-forty-eight, list-product-multiples-of-forty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase205(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-third '(" + " ".join(str(i) for i in range(1, 65)) + "))", 63)
        self.check("(list-sixty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fiftieth-powers '(1 2 3))", 1 + 2**50 + 3**50)
        self.check("(list-sum-fiftieth-powers '())", 0)
        self.check("(list-sum-fiftieth-powers '(-2))", 2**50)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-forty-eight '(48 49 96 144 100))", 3)
        self.check("(list-count-multiples-of-forty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-forty-eight '(48 49 96 144 100))", 288)
        self.check("(list-sum-multiples-of-forty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-forty-seven '(47 48 94))", 4418)
        self.check("(list-product-multiples-of-forty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
