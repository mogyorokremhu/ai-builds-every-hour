"""Phase 286: list-hundred-forty-fourth, list-sum-hundred-thirty-first-powers, list-count/sum-multiples-of-hundred-twenty-nine, list-product-multiples-of-hundred-twenty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase286(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-fourth '(" + " ".join(str(i) for i in range(1, 147)) + "))", 144)
        self.check("(list-hundred-forty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-first-powers '(1 2 3))", 1 + 2**131 + 3**131)
        self.check("(list-sum-hundred-thirty-first-powers '())", 0)
        self.check("(list-sum-hundred-thirty-first-powers '(-2))", -(2**131))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-nine '(129 130 258 387 128))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-nine '(129 130 258 387 128))", 774)
        self.check("(list-sum-multiples-of-hundred-twenty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-eight '(128 129 256))", 128 * 256)
        self.check("(list-product-multiples-of-hundred-twenty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
