"""Phase 246: list-hundred-fourth, list-sum-ninety-first-powers, list-count/sum-multiples-of-eighty-nine, list-product-multiples-of-eighty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase246(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fourth '(" + " ".join(str(i) for i in range(1, 106)) + "))", 104)
        self.check("(list-hundred-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-first-powers '(1 2 3))", 1 + 2**91 + 3**91)
        self.check("(list-sum-ninety-first-powers '())", 0)
        self.check("(list-sum-ninety-first-powers '(-2))", -(2**91))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-nine '(89 90 178 267 99))", 3)
        self.check("(list-count-multiples-of-eighty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-nine '(89 90 178 267 99))", 534)
        self.check("(list-sum-multiples-of-eighty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-eight '(88 89 176))", 88 * 176)
        self.check("(list-product-multiples-of-eighty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
