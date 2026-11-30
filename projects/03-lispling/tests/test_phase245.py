"""Phase 245: list-hundred-third, list-sum-ninetieth-powers, list-count/sum-multiples-of-eighty-eight, list-product-multiples-of-eighty-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase245(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-third '(" + " ".join(str(i) for i in range(1, 105)) + "))", 103)
        self.check("(list-hundred-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninetieth-powers '(1 2 3))", 1 + 2**90 + 3**90)
        self.check("(list-sum-ninetieth-powers '())", 0)
        self.check("(list-sum-ninetieth-powers '(-2))", 2**90)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-eight '(88 89 176 264 99))", 3)
        self.check("(list-count-multiples-of-eighty-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-eight '(88 89 176 264 99))", 528)
        self.check("(list-sum-multiples-of-eighty-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-seven '(87 88 174))", 87 * 174)
        self.check("(list-product-multiples-of-eighty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
